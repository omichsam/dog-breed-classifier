#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/prepare_uploaded_images.py
#
# PURPOSE: Prepares the 4 images for the "Classifying Uploaded Images" step.
#          For each photo you give it, it:
#            - crops the photo to a square (centre crop)
#            - converts it to a JPEG with the .jpg extension
#            - saves it in uploaded_images/ with the required filename
#          It also creates Dog_02.jpg as a horizontal mirror of Dog_01.jpg.
#
# Example call:
#    python prepare_uploaded_images.py --dog my_dog.png \
#        --animal frog.jpg --animal-name Frog \
#        --object mug.jpg --object-name Coffee_mug
#
#    This creates in uploaded_images/:
#        Dog_01.jpg, Dog_02.jpg, Frog_01.jpg, Coffee_mug_01.jpg
##
import argparse
import os
from PIL import Image, ImageOps

OUT_DIR = 'uploaded_images'


def format_name(name):
    """Turns e.g. 'black bear' or 'Black_Bear' into 'Black_bear'."""
    words = name.replace(' ', '_').split('_')
    words = [w for w in words if w]
    return '_'.join(words).capitalize()


def square_jpg(src_path, dst_path, size=None):
    """Centre-crops src_path to a square and saves it as a JPEG."""
    img = Image.open(src_path)
    img = ImageOps.exif_transpose(img)  # respect phone camera rotation
    # The models need RGB images with exactly 3 channels. Images with an
    # alpha (transparency) channel are placed on a white background first.
    if img.mode in ('RGBA', 'LA', 'P'):
        img = img.convert('RGBA')
        background = Image.new('RGB', img.size, (255, 255, 255))
        background.paste(img, mask=img.split()[3])
        img = background
    else:
        img = img.convert('RGB')
    side = min(img.size)
    left = (img.width - side) // 2
    top = (img.height - side) // 2
    img = img.crop((left, top, left + side, top + side))
    if size:
        img = img.resize((size, size))
    img.save(dst_path, 'JPEG', quality=95)
    return img


def main():
    parser = argparse.ArgumentParser(
        description='Prepare the 4 images for the uploaded_images folder.')
    parser.add_argument('--dog', required=True,
                        help='path to your dog photo (becomes Dog_01.jpg)')
    parser.add_argument('--animal', required=True,
                        help='path to a photo of an animal that is not a dog')
    parser.add_argument('--animal-name', required=True,
                        help="the animal's name, e.g. 'Frog' or 'Black bear'")
    parser.add_argument('--object', required=True,
                        help='path to a photo of something that is not an animal')
    parser.add_argument('--object-name', required=True,
                        help="the object's name, e.g. 'Coffee mug'")
    parser.add_argument('--size', type=int, default=None,
                        help='optional: resize to SIZE x SIZE pixels')
    args = parser.parse_args()

    os.makedirs(OUT_DIR, exist_ok=True)

    outputs = {
        'Dog_01.jpg': args.dog,
        format_name(args.animal_name) + '_01.jpg': args.animal,
        format_name(args.object_name) + '_01.jpg': args.object,
    }
    for filename, src in outputs.items():
        img = square_jpg(src, os.path.join(OUT_DIR, filename), args.size)
        print('Saved {:30} {}x{}'.format(filename, img.width, img.height))

    # Dog_02.jpg = horizontal mirror image of Dog_01.jpg
    dog = Image.open(os.path.join(OUT_DIR, 'Dog_01.jpg'))
    ImageOps.mirror(dog).save(os.path.join(OUT_DIR, 'Dog_02.jpg'),
                              'JPEG', quality=95)
    print('Saved {:30} (mirror of Dog_01.jpg)'.format('Dog_02.jpg'))

    print('\nDone. Now run:  sh run_models_batch_uploaded.sh')


if __name__ == '__main__':
    main()
