{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 20,
   "id": "e3a4c395-945d-4546-ab0e-ebd3e216bd9d",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "The prediction is [1] model\n"
     ]
    }
   ],
   "source": [
    "import json\n",
    "import requests\n",
    "url = 'http://127.0.0.1:8003/model'\n",
    "\n",
    "request_data = json.dumps({'age':40, 'salary':50000})\n",
    "response = requests.post(url,request_data)\n",
    "print (response.text)\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "13a5923d-fdb3-4d4b-820d-99a9a62aab16",
   "metadata": {},
   "outputs": [],
   "source": []
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "b609b86f-60ba-46f0-86c1-439e99659947",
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
