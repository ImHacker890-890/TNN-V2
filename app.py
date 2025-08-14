from flask import Flask
from main import Training
app = Flask(__name__)
@app.route('/train')
def main():
  return('You model is training')
  train()
