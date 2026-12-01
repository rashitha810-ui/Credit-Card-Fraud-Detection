#!/usr/bin/env python
# coding: utf-8

# In[6]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os
sns.set_style("whitegrid")


# In[7]:


df=pd.read_csv("D:\\archive.zip")
df


# In[8]:


df.shape


# In[9]:


df.head()


# In[10]:


df.info()


# In[11]:


df.describe()


# In[13]:


df.isnull().sum()


# In[19]:


plt.figure(figsize=(8,5))
sns.boxplot(x='Class',y='Amount',data=df)
plt.title('Boxplot of Transaction Class(0=Normal,1=Fraud)')
plt.ylabel('Tranaction Amount')
plt.show()


# In[20]:


sns.histplot(df["Time"])


# In[4]:


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("D:\\archive.zip")
corr=df.corr()
plt.figure(figsize=(16,12))
sns.heatmap(corr,cmap="coolwarm",annot=False,linewidth=0.5)
plt.title("Credit Card Fraud Detection-Correlation Heatmap")
plt.tight_layout()
plt.show()


# In[ ]:




