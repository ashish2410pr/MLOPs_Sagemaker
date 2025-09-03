import pandas as pd
import boto3
import sagemaker
from sklearn.model_selection import train_test_split

sm_boto=boto3.client("sagemaker")
sess=sagemaker.Session()
region=sess.boto_session.region_name
bucket="mobsagemakerbucket23"

df=pd.read_csv("mob_price_classification_train.csv")

df.head()


