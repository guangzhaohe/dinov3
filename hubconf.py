# Copyright (c) Meta Platforms, Inc. and affiliates.
#
# This software may be used and distributed in accordance with
# the terms of the DINOv3 License Agreement.

# RoMaV2 only needs this backbone. Avoid importing DINOv3's optional detection,
# segmentation, depth, and text stacks, which require a newer PyTorch API than
# the production pipeline image.
from dinov3.hub.backbones import dinov3_vitl16

dependencies = ["torch", "numpy"]
