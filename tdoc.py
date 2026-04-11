from flask import Flask, render_template, request, url_for
import os
import joblib
import cv2
app = Flask(__name__)
UPLOAD_FOLDER = 'static/uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
model_path='lr_model.joblib'
model=joblib.load(model_path)
def ameliorer_contraste(image):
    b, g, r = cv2.split(image)  
    b = cv2.equalizeHist(b)
    g = cv2.equalizeHist(g)
    r = cv2.equalizeHist(r)
    new_image = cv2.merge((b, g, r)) 
    return new_image
def mean_filter(image, kernel_size):
    return cv2.blur(image, kernel_size)
def preprocess_and_predict(image_path, model, target_size=(128, 128)):
    image = cv2.imread(image_path)
    image_resized = cv2.resize(image, target_size)
    cont_img = ameliorer_contraste(image_resized)
    filtered = mean_filter(cont_img, (3, 3))
    filtered = filtered / 255.0
    filtered = filtered.flatten().reshape(1, -1)
    prediction = model.predict(filtered)
    return prediction
@app.route('/')
def index():
    return render_template('index.html')
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    msg = None
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        subject = request.form['subject']
        message = request.form['message']
        if name!='' and email!='' and subject !='' and message!='':
         try:
            with open('user_data.txt', 'a') as f:
                f.write(f"Name: {name},Email: {email},Subject: {subject},Message: {message}\n")
            msg = 1
         except Exception:
            msg = 0
        else: 
          msg=2
    return render_template('contact.html', msg=msg)
@app.route('/about')   
def about():
     return render_template('about.html')
@app.route('/detection')   
def detection():
     return render_template('detection.html')
@app.route('/predict', methods=['GET', 'POST'])
def predict():
    msg=''
    if request.method == 'POST':
        if 'image' not in request.files:
            msg='Aucun fichier sélectionné'
        file = request.files['image']
        if file.filename == '':
            msg='Aucun fichier sélectionné'
        if file:
            filename = file.filename
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
            file.save(filepath)
            file_url = 'uploads/'+filename
            prediction = preprocess_and_predict(filepath, model, target_size=(128, 128))
            if prediction==0:
             pred='malade'
            else:
             pred='saine'
            return render_template('detection.html', prediction=pred,file=file_url)
    return render_template('detection.html',msg=msg)
if __name__ == '__main__':
    app.run(debug=False)