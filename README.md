# Predicting Implied Volatility and Pricing of European Options

## Description

Options are a popular financial derivative that gives its owner the right, but not the obligation to either buy (call), or sell (put), the underlying asset of the contract at an agreed upon price, called the strike price, at an agreed upon expiration date. In European style options, the owner of the option can only exercise it at the expiration date. In American style options, the owner can exercise the option before the expiration date if they wish. The underlying asset can be any kind of financial security or asset, such as a bond, stock, index, or currency. The price of an option, also referred to as the mark price of the option, is a premium that one must pay to the seller of an options contract in order to have it. The implied volatility of an option is a measure of how much the price of the underlying asset will fluctuate in the future. It is a key parameter when deciding the price of an option. In this project, machine learning regression modles are built to predict the implied volatility and pricing of a European options. These models are then trained on data sets containing the details of European style options that have an index as the underlying asset. Scikit-learn, an open source machine learning library, was used to build and train these models. 

# Instructions

## Installing Libraries

Make sure you have version 2.7 of python or newer. You can check your version by using the command python -v at the command line. Then, 
install the following python libraries by using these commands:

<<<<<<< HEAD
<<<<<<< HEAD
```
pip install pandas

pip install numpy

pip install scikit-learn
```

## Running the Models

To use our neural network models, first run this line of code to get to the correct directory 

=======
=======
```
pip install pandas
>>>>>>> 8e7754f (Update)

pip install numpy

pip install scikit-learn
```


## Running the Models

To use our neural network models, first run this line of code to get to the correct directory 

<<<<<<< HEAD
>>>>>>> 1b27109 (Updated back ticks)
`cd Models/neural_networks`

To run the network, go to the command line and type in either one of these lines:

<<<<<<< HEAD
```
python3 network_iv.py

python3 network_price.py

python3 network_both.py
```

The first line will run the model that predicts the implied volatility, the second will predict the mark price, and the third line will predict both. Then, you will input the name of the file that contains the dataset to be used for training and testing. Input one of these 3 lines:

```
~/ML_and_Options/iv/RUT/RUT_iv.csv

~/ML_and_Options/iv/GSPC/GSPC_iv.csv

~/ML_and_Options/iv/IXIC/IXIC_iv.csv
```
=======
=======
```
cd Models/neural_networks
```

To run the network, go to the command line and type in either one of these lines:

```
python3 network_iv.py
>>>>>>> 8e7754f (Update)

python3 network_price.py

python3 network_both.py
```

The first line will run the model that predicts the implied volatility, the second will predict the mark price, and the third line will predict both. Then, you will input the name of the file that contains the dataset to be used for training and testing. Input one of these 3 lines:


```
~/ML_and_Options/iv/RUT/RUT_iv.csv

~/ML_and_Options/iv/GSPC/GSPC_iv.csv

~/ML_and_Options/iv/IXIC/IXIC_iv.csv
```

>>>>>>> 1b27109 (Updated back ticks)

The first line will use the dataset that has the Russell 2000 index as the underlying asset in the options contract, the second line will use the dataset that has the S & P 500 index as the underlying, and the third line will use the dataset that has the Nasdaq index as the underlying.

Of course, you can use your own datasets for training, just make sure to specify the path to the file. Feel free to play around with the input variables, you may have some other data features you want to include. Lastly, these models should work for options contract that have any underlying asset, due to the hyper parameter tuning. 



