# Predicting Implied Volatility and Pricing of European Options

## Description

Options are a popular financial derivative that gives its owner the right, but not the obligation to either buy (call), or sell (put), the underlying asset of the contract at an agreed upon price, called the strike price, at an agreed upon expiration date. In European style options, the owner of the option can only exercise it at the expiration date. In American style options, the owner can exercise the option before the expiration date if they wish. The underlying asset can be any kind of financial security or asset, such as a bond, stock, index, or currency. The price of an option, also referred to as the mark price of the option, is a premium that one must pay to the seller of an options contract in order to have it. The implied volatility of an option is a measure of how much the price of the underlying asset will fluctuate in the future. It is a key parameter when deciding the price of an option. In this project, machine learning regression modles are built to predict the implied volatility and pricing of a European options. These models are then trained on data sets containing the details of European style options that have an index as the underlying asset. Scikit-learn, an open source machine learning library, was used to build and train these models. 

### Instructions

To be able to install and run this project, make sure to follow these prerequistes.

Make sure you have version 2.7 of python or newer. You can check your version by using the command python -v at the command line. Then, 
install the following python libraries by using these commands:

pip install pandas

pip install numpy

pip install scikit-learn

Now that you have these libraries installed, you are ready to use the contents of this project. All of the folders besides the Modeling folder contain the datasets. In the iv folder, you will find the datasets that have all of the data in the other folders combined. These are the datasets we used for training. To use our models, make sure you have your own data ready in a pandas dataframe in a similar format to our datasets. Then, copy the files from the Modeling folder. There are three files in this folder, one of them is a model that predicts only option price, the other only implied volatility, and the last one both price and implied volatility. Go into the code and adjust the names of the columns as needed to match your own data. Now, you can run the code and train your own model. Make sure you are in the correct directory before running the code. Get there by executing this line of code in the command line:

cd Models/neural_networks

To run the file, go to the command line and type in either one of these lines:

python3 network_iv.py

python3 network_price.py

python3 network_both.py

The first line will run the model that predicts the implied volatility, the second will predict the mark price, and the third line will predict both. Then, you will input the name of the file that contains the dataset to be used for training and testing. You can input one of these 3 lines:

~/ML_and_Options/iv/RUT/RUT_iv.csv

~/ML_and_Options/iv/GSPC/GSPC_iv.csv

~/ML_and_Options/iv/IXIC/IXIC_iv.csv

Of course, you can use your own datasets for training, make sure to specify the path to the file. Feel free to play around with the input variables, you may have some other data features you want to include. Lastly, these models should work for options contract that have any underlying asset, due to the hyper parameter tuning. 



