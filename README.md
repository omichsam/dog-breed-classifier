# Dog Breed Classifier – Image Classification for a City Dog Show

Project for Udacity's **AI Programming with Python** Nanodegree.

The city dog show checks registration photos to make sure every contestant is
really a dog. This program uses a pretrained convolutional neural network
(CNN) to:

1. Identify which pet images are of dogs and which aren't.
2. Classify the breed of dog for the images that are of dogs.
3. Compare three CNN architectures – **ResNet**, **AlexNet** and **VGG** – to
   find the "best" one for objectives 1 and 2.
4. Time each architecture, to weigh accuracy against runtime.

The classifier (`classifier.py`) was provided; the project work is the Python
code that uses it.

## How it works

| Step | File | What it does |
|---|---|---|
| Timing | `check_images.py` | Measures total runtime and prints it as `hh:mm:ss` |
| 1. Command line arguments | `get_input_args.py` | `--dir` (default `pet_images/`), `--arch` (default `vgg`), `--dogfile` (default `dognames.txt`) |
| 2. Pet image labels | `get_pet_labels.py` | Builds labels from filenames, e.g. `Boston_terrier_02259.jpg` → `boston terrier` |
| 3. Classify images | `classify_images.py` | Runs the CNN on each image and records whether its label matches the pet label |
| 4. Dog / not dog | `adjust_results4_isadog.py` | Uses `dognames.txt` to mark each label as a dog or not |
| 5. Statistics | `calculates_results_stats.py` | Counts and percentages: % dogs correct, % not-dogs correct, % breeds correct, % label matches |
| 6. Print results | `print_results.py` | Prints the summary and, optionally, the misclassified dogs and breeds |

Results are stored in a dictionary of lists:

```python
{'Beagle_01141.jpg': ['beagle', 'walker hound, walker foxhound', 0, 1, 1]}
#                     pet label  classifier label                match pet-is-dog classifier-is-dog
```

## Running it

Requires Python 3 with `torch`, `torchvision` and `pillow`.

```bash
# One model
python check_images.py --dir pet_images/ --arch vgg --dogfile dognames.txt

# All three models on the 40 pet images -> resnet/alexnet/vgg_pet-images.txt
sh run_models_batch.sh

# All three models on your own 4 images -> *_uploaded-images.txt
python prepare_uploaded_images.py --dog my_dog.jpg \
    --animal frog.jpg --animal-name Frog \
    --object mug.jpg --object-name "Coffee mug"
sh run_models_batch_uploaded.sh
```

`prepare_uploaded_images.py` crops each photo to a square, converts it to a
3-channel RGB `.jpg`, names it as the project requires, and creates
`Dog_02.jpg` as a mirror image of `Dog_01.jpg`.

## Results

Results for each model are in `resnet_pet-images.txt`,
`alexnet_pet-images.txt` and `vgg_pet-images.txt`. Answers to the uploaded
image questions are in `check_images.txt`.
