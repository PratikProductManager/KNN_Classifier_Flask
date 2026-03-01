{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "27dc96e9-8979-4380-940d-2196e4756513",
   "metadata": {},
   "outputs": [],
   "source": [
    "import numpy as np"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 2,
   "id": "9f3f3d48-7f1f-4ee2-b76a-89f9a2e80d41",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pickle"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 3,
   "id": "008a3e71-f521-4632-af2e-ae83cbf929de",
   "metadata": {},
   "outputs": [],
   "source": [
    "from flask import Flask, request"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 4,
   "id": "53d22d24-f49b-4cb9-b6c1-9b04b14b6e59",
   "metadata": {},
   "outputs": [],
   "source": [
    "local_classifier=pickle.load(open('classifier.pickle','rb'))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": 5,
   "id": "43e7eded-26f9-4a72-8621-a5c14c67cfd7",
   "metadata": {},
   "outputs": [],
   "source": [
    "local_scaler=pickle.load(open('sc.pickle','rb'))"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "f2f0d72b-afd5-4d12-a670-b796136befb1",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "5890a911-8d68-4153-8931-7759799e877e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      " * Serving Flask app '__main__'\n",
      " * Debug mode: off\n"
     ]
    },
    {
     "name": "stderr",
     "output_type": "stream",
     "text": [
      "WARNING: This is a development server. Do not use it in a production deployment. Use a production WSGI server instead.\n",
      " * Running on http://127.0.0.1:8003\n",
      "Press CTRL+C to quit\n",
      "C:\\Users\\Pratik Ravindra\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\sklearn\\utils\\validation.py:2691: UserWarning: X does not have valid feature names, but StandardScaler was fitted with feature names\n",
      "  warnings.warn(\n",
      "127.0.0.1 - - [01/Mar/2026 11:50:04] \"POST /model HTTP/1.1\" 200 -\n",
      "C:\\Users\\Pratik Ravindra\\AppData\\Local\\Programs\\Python\\Python313\\Lib\\site-packages\\sklearn\\utils\\validation.py:2691: UserWarning: X does not have valid feature names, but StandardScaler was fitted with feature names\n",
      "  warnings.warn(\n",
      "127.0.0.1 - - [01/Mar/2026 11:50:15] \"POST /model HTTP/1.1\" 200 -\n"
     ]
    }
   ],
   "source": [
    "app = Flask(__name__)\n",
    "@app.route('/model',methods=['POST'])\n",
    "def hello_world():\n",
    "    request_data = request.get_json(force=True)\n",
    "    age= request_data['age']\n",
    "    salary=request_data['salary']\n",
    "    new_prediction = local_classifier.predict(local_scaler.transform(np.array([[age,salary]])))\n",
    "    return \"The prediction is {} model\".format(new_prediction)\n",
    "    print (age)\n",
    "    print (salary)\n",
    "\n",
    "if __name__ == \"__main__\":\n",
    "    app.run(port=8003, debug=False, use_reloader=False)"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "8aed6391-7ebf-4c08-b7ba-d9c69745a434",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3 (ipykernel)",
   "language": "python",
   "name": "python3"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.12"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
