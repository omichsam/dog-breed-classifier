#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# */AIPND-revision/intropyproject-classify-pet-images/get_pet_labels.py
#                                                                             
# PROGRAMMER: 
# DATE CREATED:                                  
# REVISED DATE: 
# PURPOSE: Create the function get_pet_labels that creates the pet labels from 
#          the image's filename. This function inputs: 
#           - The Image Folder as image_dir within get_pet_labels function and 
#             as in_arg.dir for the function call within the main function. 
#          This function creates and returns the results dictionary as results_dic
#          within get_pet_labels function and as results within main. 
#          The results_dic dictionary has a 'key' that's the image filename and
#          a 'value' that's a list. This list will contain the following item
#          at index 0 : pet image label (string).
#
##
# Imports python modules
from os import listdir

# TODO 2: Define get_pet_labels function below please be certain to replace None
#       in the return statement with results_dic dictionary that you create 
#       with this function
# 
def get_pet_labels(image_dir):
    """
    Creates a dictionary of pet labels (results_dic) based upon the filenames
    of the image files, e.g. 'Boston_terrier_02259.jpg' -> 'boston terrier'.
    Parameters:
     image_dir - The (full) path to the folder of images (string)
    Returns:
      results_dic - Dictionary with 'key' as image filename and 'value' as a
      List. The list contains for following item:
         index 0 = pet image label (string)
    """
    results_dic = dict()
    for filename in listdir(image_dir):
        # Skip hidden files such as .DS_Store
        if filename.startswith('.'):
            continue
        # Keep only the alphabetic words of the filename (drops numbers & .jpg)
        name_without_ext = filename.rsplit('.', 1)[0]
        words = [word for word in name_without_ext.lower().split('_')
                 if word.isalpha()]
        pet_label = ' '.join(words).strip()
        if filename not in results_dic:
            results_dic[filename] = [pet_label]
        else:
            print("** Warning: Duplicate file exists in directory:", filename)
    return results_dic
