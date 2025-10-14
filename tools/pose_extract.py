#!/usr/bin/env python3
"""
pose_extract.py - MediaPipe を使用したポーズ抽出ツール

動画または連番画像からポーズキーポイントを抽出し、
JSON と可視化画像を出力する。

依存パッケージ:
  - mediapipe
  - opencv-python
  - numpy

使用例:
  # 動画から抽出
  python tools/pose_extract.py --video input.mp4 --out poses/run_sequence

  # 連番画像から抽出
  python tools/pose_extract.py --images frames/*.jpg --out poses/release

  # ControlNet用に自動コピー
  python tools/pose_extract.py --video input.mp4 --out poses/scene01 --copy-to-controlnet
"""

import argparse
import json
import os
import shutil
import sys
from pathlib import Path
from typing import List, Optional, Tuple

import cv2
import numpy as np

try:
    import mediapipe as mp
except ImportError:
    print("Error: mediapipe is not installed.")
    print("Install with: pip install mediapipe")
    sys.exit(1)


class PoseExtractor:
    """MediaPipe を使用したポーズ抽出クラス"""

    def __init__(
        self,
        min_detection_confidence: float = 0.5,
        min_tracking_confidence: float = 0.5,
        model_complexity: int = 1,
    ):
        """
        Args:
            min_detection_confidence: 検出の最小信頼度 (0.0-1.0)
            min_tracking_confidence: トラッキングの最小信頼度 (0.0-1.0)
            model_complexity: モデルの複雑さ (0, 1, 2)
        """
        self.mp_pose = mp.solutions.pose
        self.mp_drawing = mp.solutions.drawing_utils
        self.mp_drawing_styles = mp.solutions.drawing_styles

        self.pose = self.mp_pose.Pose(
            min_detection_confidence=min_detection_confidence,
            min_tracking_confidence=min_tracking_confidence,
            model_complexity=model_complexity,
        )

    def extract_from_video(
        self, video_path: str, output_dir: str, frame_interval: int = 1
    ) -> List[dict]:
        """
        動画からポーズを抽出

        Args:
            video_path: 入力動画パス
            output_dir: 出力ディレクトリ
            frame_interval: フレーム抽出間隔（1=全フレーム、2=1フレームおき）

        Returns:
            抽出されたポーズデータのリスト
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            raise IOError(f"Failed to open video: {video_path}")

        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        print(f"Video: {video_path}")
        print(f"FPS: {fps}, Total frames: {total_frames}")
        print(f"Frame interval: {frame_interval}")

        poses = []
        frame_idx = 0
        saved_count = 0

        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            # フレーム間引き
            if frame_idx % frame_interval != 0:
                frame_idx += 1
                continue

            # ポーズ抽出
            pose_data = self._process_frame(frame, frame_idx)

            if pose_data:
                # JSON保存
                json_path = output_path / f"frame_{frame_idx:06d}.json"
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(pose_data, f, indent=2, ensure_ascii=False)

                # 可視化画像保存
                vis_image = self._draw_pose(frame, pose_data)
                png_path = output_path / f"frame_{frame_idx:06d}.png"
                cv2.imwrite(str(png_path), vis_image)

                poses.append(pose_data)
                saved_count += 1

                if saved_count % 10 == 0:
                    print(f"Processed: {saved_count} frames")

            frame_idx += 1

        cap.release()
        print(f"\nTotal extracted: {saved_count} poses")
        print(f"Output directory: {output_path.absolute()}")

        return poses

    def extract_from_images(
        self, image_paths: List[str], output_dir: str
    ) -> List[dict]:
        """
        連番画像からポーズを抽出

        Args:
            image_paths: 入力画像パスのリスト
            output_dir: 出力ディレクトリ

        Returns:
            抽出されたポーズデータのリスト
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)

        print(f"Processing {len(image_paths)} images...")

        poses = []
        for idx, img_path in enumerate(image_paths):
            frame = cv2.imread(img_path)
            if frame is None:
                print(f"Warning: Failed to load image: {img_path}")
                continue

            # ポーズ抽出
            pose_data = self._process_frame(frame, idx)

            if pose_data:
                # ファイル名を元画像から取得
                base_name = Path(img_path).stem

                # JSON保存
                json_path = output_path / f"{base_name}.json"
                with open(json_path, "w", encoding="utf-8") as f:
                    json.dump(pose_data, f, indent=2, ensure_ascii=False)

                # 可視化画像保存
                vis_image = self._draw_pose(frame, pose_data)
                png_path = output_path / f"{base_name}.png"
                cv2.imwrite(str(png_path), vis_image)

                poses.append(pose_data)

            if (idx + 1) % 10 == 0:
                print(f"Processed: {idx + 1}/{len(image_paths)} images")

        print(f"\nTotal extracted: {len(poses)} poses")
        print(f"Output directory: {output_path.absolute()}")

        return poses

    def _process_frame(self, frame: np.ndarray, frame_idx: int) -> Optional[dict]:
        """
        フレームからポーズを抽出

        Args:
            frame: 入力画像（BGR）
            frame_idx: フレーム番号

        Returns:
            ポーズデータ（JSON形式）、検出失敗時はNone
        """
        # BGR to RGB
        image_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        image_rgb.flags.writeable = False

        # ポーズ検出
        results = self.pose.process(image_rgb)

        if not results.pose_landmarks:
            return None

        # キーポイント抽出
        h, w, _ = frame.shape
        landmarks = []

        for idx, landmark in enumerate(results.pose_landmarks.landmark):
            landmarks.append(
                {
                    "id": idx,
                    "name": self.mp_pose.PoseLandmark(idx).name,
                    "x": landmark.x,  # 正規化座標 (0.0-1.0)
                    "y": landmark.y,
                    "z": landmark.z,  # 深度（相対値）
                    "visibility": landmark.visibility,  # 可視性 (0.0-1.0)
                    "x_px": int(landmark.x * w),  # ピクセル座標
                    "y_px": int(landmark.y * h),
                }
            )

        pose_data = {
            "frame_index": frame_idx,
            "image_width": w,
            "image_height": h,
            "landmarks": landmarks,
            "num_landmarks": len(landmarks),
        }

        return pose_data

    def _draw_pose(self, frame: np.ndarray, pose_data: dict) -> np.ndarray:
        """
        ポーズを画像に描画

        Args:
            frame: 入力画像（BGR）
            pose_data: ポーズデータ

        Returns:
            可視化画像
        """
        # MediaPipe形式に変換
        landmarks = pose_data["landmarks"]
        landmark_list = self.mp_pose.PoseLandmark

        # 描画用のダミーオブジェクト作成
        class DummyLandmark:
            def __init__(self, x, y, z, visibility):
                self.x = x
                self.y = y
                self.z = z
                self.visibility = visibility

        class DummyLandmarks:
            def __init__(self, landmarks_data):
                self.landmark = [
                    DummyLandmark(
                        lm["x"], lm["y"], lm["z"], lm["visibility"]
                    )
                    for lm in landmarks_data
                ]

        dummy_landmarks = DummyLandmarks(landmarks)

        # 描画
        annotated_image = frame.copy()
        self.mp_drawing.draw_landmarks(
            annotated_image,
            dummy_landmarks,
            self.mp_pose.POSE_CONNECTIONS,
            landmark_drawing_spec=self.mp_drawing_styles.get_default_pose_landmarks_style(),
        )

        return annotated_image

    def close(self):
        """リソースを解放"""
        self.pose.close()


def copy_to_controlnet(output_dir: str, controlnet_dir: str = "art/controlnet_inputs/openpose"):
    """
    生成した可視化PNG をControlNet入力ディレクトリにコピー

    Args:
        output_dir: ポーズ出力ディレクトリ
        controlnet_dir: ControlNet入力ディレクトリ
    """
    output_path = Path(output_dir)
    controlnet_path = Path(controlnet_dir)
    controlnet_path.mkdir(parents=True, exist_ok=True)

    png_files = list(output_path.glob("*.png"))

    if not png_files:
        print("Warning: No PNG files found to copy.")
        return

    print(f"\nCopying {len(png_files)} PNG files to {controlnet_path}...")

    for png_file in png_files:
        dest = controlnet_path / png_file.name
        shutil.copy2(png_file, dest)

    print(f"✓ Copied {len(png_files)} files to {controlnet_path.absolute()}")


def main():
    parser = argparse.ArgumentParser(
        description="MediaPipe Pose Extraction Tool",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # 動画から抽出
  python tools/pose_extract.py --video input.mp4 --out poses/run_sequence

  # 連番画像から抽出
  python tools/pose_extract.py --images frames/*.jpg --out poses/release

  # ControlNet用に自動コピー
  python tools/pose_extract.py --video input.mp4 --out poses/scene01 --copy-to-controlnet

  # フレーム間引き（2フレームおき）
  python tools/pose_extract.py --video input.mp4 --out poses/slow --interval 2
        """,
    )

    # 入力オプション
    input_group = parser.add_mutually_exclusive_group(required=True)
    input_group.add_argument(
        "--video", "-v", type=str, help="入力動画ファイルパス"
    )
    input_group.add_argument(
        "--images", "-i", type=str, nargs="+", help="入力画像ファイルパス（複数指定可）"
    )

    # 出力オプション
    parser.add_argument(
        "--out", "-o", type=str, required=True, help="出力ディレクトリ"
    )

    # MediaPipeオプション
    parser.add_argument(
        "--min-detection-confidence",
        type=float,
        default=0.5,
        help="検出の最小信頼度 (0.0-1.0, default: 0.5)",
    )
    parser.add_argument(
        "--min-tracking-confidence",
        type=float,
        default=0.5,
        help="トラッキングの最小信頼度 (0.0-1.0, default: 0.5)",
    )
    parser.add_argument(
        "--model-complexity",
        type=int,
        choices=[0, 1, 2],
        default=1,
        help="モデルの複雑さ (0: Lite, 1: Full, 2: Heavy, default: 1)",
    )

    # 動画処理オプション
    parser.add_argument(
        "--interval",
        type=int,
        default=1,
        help="フレーム抽出間隔（1=全フレーム、2=1フレームおき、default: 1）",
    )

    # ControlNetオプション
    parser.add_argument(
        "--copy-to-controlnet",
        action="store_true",
        help="生成したPNGをControlNet入力ディレクトリにコピー",
    )
    parser.add_argument(
        "--controlnet-dir",
        type=str,
        default="art/controlnet_inputs/openpose",
        help="ControlNet入力ディレクトリ (default: art/controlnet_inputs/openpose)",
    )

    args = parser.parse_args()

    # PoseExtractor初期化
    extractor = PoseExtractor(
        min_detection_confidence=args.min_detection_confidence,
        min_tracking_confidence=args.min_tracking_confidence,
        model_complexity=args.model_complexity,
    )

    try:
        # ポーズ抽出
        if args.video:
            poses = extractor.extract_from_video(
                args.video, args.out, frame_interval=args.interval
            )
        else:  # args.images
            poses = extractor.extract_from_images(args.images, args.out)

        # サマリー保存
        summary = {
            "total_poses": len(poses),
            "output_directory": args.out,
            "input_source": args.video if args.video else "image_sequence",
            "settings": {
                "min_detection_confidence": args.min_detection_confidence,
                "min_tracking_confidence": args.min_tracking_confidence,
                "model_complexity": args.model_complexity,
            },
        }

        summary_path = Path(args.out) / "summary.json"
        with open(summary_path, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2, ensure_ascii=False)

        print(f"\n✓ Summary saved: {summary_path.absolute()}")

        # ControlNetディレクトリにコピー
        if args.copy_to_controlnet:
            copy_to_controlnet(args.out, args.controlnet_dir)

        print("\n✓ Pose extraction completed successfully!")

    except Exception as e:
        print(f"\n✗ Error: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc()
        sys.exit(1)

    finally:
        extractor.close()


if __name__ == "__main__":
    main()
