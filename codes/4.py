def get_significant_vars(lm):
    var_p_vals_df=pd.DataFrame(lm.pvalues)
    var_p_vals_df['vars']=var_p_vals_df.index
    var_p_vals_df.columns=['pvals','vars']
    return list(var_p_vals_df[var_p_vals_df.pvals<=0.5]['vars'])
significant_vars=get_significant_vars(model)
final_logit=sm.Logit(train_y,sm.add_constant(train_X[significant_vars],has_constant='add')).fit()
final_logit.summary2()

coefs=final_logit.params.drop("const",errors="ignore").sort_values(ascending=False)
positive=coefs[coefs>0]
negative=coefs[coefs<0]
print(positive)
print(negative)

import pandas as pd
import numpy as np
import statsmodels.api as sm
from sklearn.model_selection import train_test_split

df = pd.read_csv(
    r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-4\GermanCredit.csv"
)

X = list(df.columns)
X.remove('credit_risk')
y = df['credit_risk']

encoded_df = pd.get_dummies(df[X], drop_first=True)

# Convert all encoded columns to numeric
encoded_df = encoded_df.astype(float)
y = pd.to_numeric(y).astype(int)

# Add constant
X = sm.add_constant(encoded_df)

# Split the data
train_X, test_X, train_y, test_y = train_test_split(
    X, y, test_size=0.8, random_state=42
)

# Fit logistic regression again
logit = sm.Logit(train_y, train_X)
model = logit.fit()

print(model.summary2())

import matplotlib.pyplot as plt
import seaborn as sn
from sklearn import metrics

%matplotlib inline

def draw_cm(actual, predicted):
    cm = metrics.confusion_matrix(actual, predicted, labels=[1, 0])

    sn.heatmap(
        cm,
        annot=True,
        fmt='d',
        xticklabels=['Bad credit', 'Good credit'],
        yticklabels=['Bad credit', 'Good credit']
    )

    plt.ylabel('True label')
    plt.xlabel('Predicted label')
    plt.show()


# Predict probabilities
y_pred_df = pd.DataFrame({
    'actual': test_y,
    'predicted_prob': model.predict(test_X.astype(float))
})

# Classify
y_pred_df['predicted'] = (
    y_pred_df['predicted_prob'] > 0.5
).astype(int)

# Confusion matrix
draw_cm(y_pred_df['actual'], y_pred_df['predicted'])

# Classification report
print(metrics.classification_report(
    y_pred_df['actual'],
    y_pred_df['predicted'],
    zero_division=0
))

#ROC_AUC curve
def draw_roc(actual,probs):
    fpr,tpr,thresholds=metrics.roc_curve(actual,probs,drop_intermediate=False)
    auc_score=metrics.roc_auc_score(actual,probs)
    plt.figure(figsize=(8,6))
    plt.plot(fpr,tpr,label='ROC curve(area=%0.2f)'%auc_score)
    plt.plot([0,1],[0,1],'k--')
    plt.xlim([0.0,1.0])
    plt.ylim([0.0,1.05])
    plt.xlabel("False positive rate")
    plt.ylabel("True positive rate")
    plt.legend(loc="lower right")
    plt.show()
    return fpr,tpr,thresholds
fpr,tpr,thresholds=draw_roc(y_pred_df.actual,y_pred_df.predicted_prob)

import pandas as pd
import numpy as np
import statsmodels.api as sm
from sklearn.model_selection import train_test_split

df = pd.read_csv(
    r"C:\Users\HP\Downloads\ML Lab Exp's\Exp-4\GermanCredit.csv"
)

X = list(df.columns)
X.remove('credit_risk')
y = df['credit_risk']

encoded_df = pd.get_dummies(df[X], drop_first=True)

# Convert all encoded columns to numeric
encoded_df = encoded_df.astype(float)
y = pd.to_numeric(y).astype(int)

# Add constant
X = sm.add_constant(encoded_df)

# Split the data
train_X, test_X, train_y, test_y = train_test_split(
    X, y, test_size=0.8, random_state=42
)

# Fit logistic regression again
logit = sm.Logit(train_y, train_X)
model = logit.fit()

print(model.summary2())
pred_prob=model.predict(test_X)

# Confusion matrix
pred_class_opt = (y_pred_df['predicted_prob'] >= 0.5).astype(int)

cm = metrics.confusion_matrix(test_y, pred_class_opt)

precision = metrics.precision_score(test_y, pred_class_opt, zero_division=0)
recall = metrics.recall_score(test_y, pred_class_opt, zero_division=0)

print("Precision:", precision)
print("Recall:", recall)

sn.heatmap(
    cm,
    annot=True,
    fmt='d',
    xticklabels=['Good credit', 'Bad credit'],
    yticklabels=['Good credit', 'Bad credit']
)

plt.xlabel("Predicted label")
plt.ylabel("True label")
plt.show()

#ROC_AUC Score
def draw_roc(actual,probs):
    fpr,tpr,thresholds=metrics.roc_curve(actual,probs,drop_intermediate=False)
    auc_score=metrics.roc_auc_score(actual,probs)
    plt.figure(figsize=(8,6))
    plt.plot(fpr,tpr,label='ROC curve(area=%0.2f)'%auc_score)
    plt.plot([0,1],[0,1],'k--')
    plt.xlim([0.0,1.0])
    plt.ylim([0.0,1.05])
    plt.xlabel("False positive rate")
    plt.ylabel("True positive rate")
    plt.legend(loc="lower right")
    plt.show()
    return fpr,tpr,thresholds
fpr,tpr,thresholds=draw_roc(test_y,pred_prob)
