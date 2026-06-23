# Phishing Email Detector

I created this project to learn more about machine learning and cybersecurity while exploring how phishing attacks can be detected automatically.

The program analyses a message or email and predicts whether it is likely to be a phishing attempt or a legitimate message. It combines a machine learning model with rule-based cybersecurity checks to produce a confidence score, risk score, and a final verdict explaining why the message may be suspicious.

The machine learning model was developed in Python using TF-IDF vectorisation and a Naive Bayes classifier. The model was trained on a custom dataset containing examples of phishing and legitimate messages.


## Main Features

* Machine learning-based phishing detection
* Confidence score for each prediction
* Risk scoring system
* Detection of urgent or pressuring language
* Detection of password requests
* Detection of suspicious action requests
* Detection of financial and banking language
* Detection of links within messages
* Final verdict explaining the level of risk


## Example Output

Prediction: phishing

Confidence: 73.1%

Risk Score: 8/10

Reasons:

* Urgent language detected
* Password request detected
* Suspicious action request detected
* Sensitive financial language detected

Verdict:
High Risk - Likely phishing attempt


## Testing and Improvements

During testing I used messages that were not included in the original training dataset to see how well the detector performed on new examples.

One issue I noticed was that some messages asking for login details or credentials were still being classified as safe. To improve this, I added more phishing examples to the training data and adjusted the verdict system so that both the machine learning prediction and the risk score were considered.

These changes significantly improved the detector's ability to identify suspicious messages while still explaining why they were flagged.


## What I Learned

Through this project I learned:

* How machine learning models can be used to classify text
* How TF-IDF converts text into numerical data
* How Naive Bayes classifiers make predictions from training data
* How AI and rule-based cybersecurity checks can work together
* How testing can reveal weaknesses in a model
* The importance of high-quality training data


## Future Improvements

If I continue developing this project, I would like to:

* Expand the training dataset with a wider range of phishing examples
* Analyse suspicious URLs in more detail
* Detect a larger variety of phishing techniques
* Improve the accuracy of the risk scoring system
* Add a graphical user interface to make the program easier to use.