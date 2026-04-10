# Dataset Recommendations for Visual Segregation

To fine-tune YOLO for visual garbage segregation, you need an annotated dataset.

## Recommended Open Datasets
1. **TACO (Trash Annotations in Context)**
   - Widely used for litter detection.
   - Contains 60+ categories of litter (can map down to plastic, paper, metal, etc.).
   - Find it at: http://tacodataset.org
   
2. **Roboflow Universe - Garbage Classification Datasets**
   - Head over to `universe.roboflow.com` and search "Garbage Detection".
   - You can export directly to YOLOv8 format which skips manual YAML configurations.

## dataset.yaml Structure Example
When you download a dataset locally, create a `dataset.yaml` for `train.py`:
```yaml
path: /absolute/path/to/dataset  # Add the absolute path to dataset
train: images/train  # train images path
val: images/val      # validation images path

# Classes
names:
  0: plastic
  1: paper
  2: metal
  3: garbage_pile
  4: person_littering
```
