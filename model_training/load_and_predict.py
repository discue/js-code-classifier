import os
import json

from model_training.results_to_ordered_list import results_to_ordered_list
from model_training.training_string_standardization import custom_standardization
from functools import cache

@cache
def load_model():
    import tensorflow as tf

    return tf.keras.models.load_model('./model_training/export/hypermodel-string_regex_punctuation.keras',
        custom_objects={"custom_standardization": custom_standardization})

@cache
def load_labels() -> object:
    labelObject = {}
    labels = os.listdir(os.getcwd() + '/model_training/data/testing')
    for index, label in enumerate(labels):
        labelObject[index] = label
    return labelObject

def check_is_likely_plain_code_result(results : object) -> bool:
    firstResult=results[0]
    if firstResult["label"] == 'plain' or firstResult["label"] == 'plain-es5':
        return firstResult["probability"] > 0.9
    return False

def predict(snippet):
    model = load_model()
    labels = load_labels()
    prediction = model.predict([snippet])
    results = results_to_ordered_list(labels, prediction)
    is_likely_plain_code = check_is_likely_plain_code_result(results)
    return {
        "is_likely_plain_code": is_likely_plain_code,
        "prediction_results": results
    }