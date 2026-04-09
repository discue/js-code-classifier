import os
import pytest
from service.app import create_app
from base64 import b64encode

@pytest.fixture()
def app():
    app = create_app()

    # other setup can go here
    yield app
    # clean up / reset resources here

@pytest.fixture()
def client(app):
    return app.test_client()

@pytest.fixture()
def runner(app):
    return app.test_cli_runner()

def getAbsolutePath(to):
    return os.getcwd() + '/model_training/data/testing/' + to

def getFileNames(folder):
    return os.listdir(getAbsolutePath(folder))

def getSampleFileContent(label):
    names = getFileNames(label)
    path = getAbsolutePath(label + '/' + names[0])
    with open(path, 'r', encoding = 'utf-8') as file:
        return file.read()

@pytest.fixture()
def uglify():
    return getSampleFileContent('uglify')

@pytest.fixture()
def jjencode():
    return getSampleFileContent('jjencode')

def test_simple_plain_example(client):
    script = "console.log('Hello World')"
    encoded_script = b64encode(script.encode("ascii")).decode("ascii")
    response = client.post("/predict", data={
            "encoded_script": encoded_script
        })
    assert response.json["is_likely_plain_code"] == True

def test_uglify_snippet_not_plain_code(client, uglify):
    encoded_script = b64encode(uglify.encode("ascii")).decode("ascii")
    response = client.post("/predict", data={
            "encoded_script": encoded_script
        })
    assert response.json["is_likely_plain_code"] == False

def test_uglify_recognized_as_uglify_code(client, uglify):
    encoded_script = b64encode(uglify.encode("ascii")).decode("ascii")
    response = client.post("/predict", data={
            "encoded_script": encoded_script
        })
    assert response.json["prediction_results"][0]['label'] == 'uglify'

def test_jjencode_not_plain_code(client, jjencode):
    encoded_script = b64encode(jjencode.encode("ascii")).decode("ascii")
    response = client.post("/predict", data={
            "encoded_script": encoded_script
        })
    assert response.json["is_likely_plain_code"] == False

def test_jjencode_recognized_as_jjencode_code(client, jjencode):
    encoded_script = b64encode(jjencode.encode("ascii")).decode("ascii")
    response = client.post("/predict", data={
            "encoded_script": encoded_script
        })
    assert response.json["prediction_results"][0]['label'] == 'jjencode'