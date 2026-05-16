import pyrebase

firebaseConfig = {

    "apiKey": "AIzaSyCvZkx2MWxoPsEF3iCdjTCsATd98RzdIFM",
  "authDomain": "fashion-gpt-51454.firebaseapp.com",
  "databaseURL": "https://fashion-gpt-51454-default-rtdb.firebaseio.com",
  "projectId": "fashion-gpt-51454",
  "storageBucket": "fashion-gpt-51454.firebasestorage.app",
  "messagingSenderId": "793776464034",
  "appId": "1:793776464034:web:c1ee962646764514c6f7fb"
}

firebase = pyrebase.initialize_app(firebaseConfig)

db = firebase.database()

