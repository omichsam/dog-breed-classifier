#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/classify_images.py
#                                                                             
# PROGRAMMER: 
# DATE CREATED:                                 
# REVISED DATE: 
# PURPOSE: Create a function classify_images that uses the classifier function 
#          to create the classifier labels and then compares the classifier 
#          labels to the pet image labels. This function inputs:
#            -The Image Folder as image_dir within classify_images and function 
#             and as in_arg.dir for function call within main. 
#            -The results dictionary as results_dic within classify_images 
#             function and results for the functin call within main.
#            -The CNN model architecture as model within classify_images function
#             and in_arg.arch for the function call within main. 
#           This function uses the extend function to add items to the list 
#           that's the 'value' of the results dictionary. You will be adding the
#           classifier label as the item at index 1 of the list and the comparison 
#           of the pet and classifier labels as the item at index 2 of the list.
#
##
# Imports classifier function for using CNN to classify images 
import os
from classifier import classifier 

# TODO 3: Define classify_images function below, specifically replace the None
#       below by the function definition of the classify_images function. 
#       Notice that this function doesn't return anything because the 
#       results_dic dictionary that is passed into the function is a mutable 
#       data type so no return is needed.
# 
def classify_images(images_dir, results_dic, model):
    """
    Creates classifier labels with the classifier function, compares them to
    the pet labels, and extends each results_dic value with:
      index 1 = classifier label (string)
      index 2 = 1/0 (int) where 1 = match between pet image and classifier
                labels and 0 = no match between labels
    Parameters:
      images_dir - The (full) path to the folder of images (string)
      results_dic - Results Dictionary (see get_pet_labels)
      model - CNN model architecture: resnet, alexnet, or vgg (string)
    Returns:
      None - results_dic is mutable data type so no return needed.
    """
    for filename in results_dic:
        image_path = os.path.join(images_dir, filename)
        model_label = classifier(image_path, model).lower().strip()
        pet_label = results_dic[filename][0]

        # A match is when the pet label appears, as whole words, in one of
        # the comma-separated terms of the classifier label. Examples:
        #   'dalmatian' in 'dalmatian, coach dog, carriage dog'  -> match
        #   'cat'       in 'tabby, tabby cat'                    -> match
        #   'cat'       in 'skunk, polecat, wood pussy'          -> NO match
        # Padding with spaces makes 'in' compare whole words only.
        model_terms = [term.strip() for term in model_label.split(',')]
        is_match = 0
        for term in model_terms:
            if (' ' + pet_label + ' ') in (' ' + term + ' '):
                is_match = 1
                break
        results_dic[filename].extend([model_label, is_match])
