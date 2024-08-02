# Predicting Implied Volatility and Pricing of European Options

## Description

Options are a popular financial derivative that gives its owner the right, but  
not the obligation to either buy (call), or sell (put), the underlying asset of  
the contract at an agreed upon price, called the strike price, at an agreed  
upon expiration date. In European style options, the owner of the option can  
only exercise it at the expiration date. In American style options, the owner  
can exercise the option before the expiration date if they wish. The underlying  
asset can be any kind of financial security or asset, such as a bond, stock,  
index, or currency. The price of an option, also referred to as the mark price  
of the option, is a premium that one must pay to the seller of an options  
contract in order to have it. The implied volatility of an option is a measure  
of how much the price of the underlying asset will fluctuate in the future. It  
is a key parameter when deciding the price of an option. In this project,  
machine learning regression models are built to predict the implied volatility  
and pricing of a European options. These models are then trained on data sets  
containing the details of European style options that have an index as the  
underlying asset.Scikit-learn, an open source machine learning library, was  
used to build and train these models.

# Instructions

## Installing Libraries

Make sure you have version 2.7 of python or newer. You can check your version  
by using the command python -v at the command line. Then, install the following  
python libraries by using these commands:

```
pip install pandas

pip install numpy

pip install scikit-learn
```

## Running the Models

### Neural Network

To use our neural network models, first run this line of code to get to the  
correct directory:

```
cd Models/neural_networks
```

To run the network, go to the command line and type in either one of these  
lines:

```
python3 network_iv.py

python3 network_price.py
```

The first line will run the model that predicts the implied volatility, the  
second will predict the mark price, and the third line will predict both. The  
program will return to you three metrics that measure the accuracy of the model,  
the mean sqaured error value, the mean absolute error, and the r2 score.  
You will also get a graph visualizing the error in the results of the model.        

### Random Forest

To use our random forest models, first run this line of code to get to the 
correct directory: 

```
cd Models/random_forests
```

If you were already in the neural network directory, then run this command to
get to the correct directory:

```
cd ../random_forests
```

Now, to run the model, go to the command line and type in either one of these 
lines:

```
python3 forest_iv.py

python3 forest_price.py
```

The first line will run the model that predicts the implied volatility, the  
second will predict the mark price, and the third line will predict both. The  
program will return to you three metrics that measure the accuracy of the model,  
the mean sqaured error value, the mean absolute error, and the r2 score.  
You will also get a graph visualizing the error in the results of the model.        

### Gradient Boosting 

To use our gradient boosting models, first run this line of code to get to the
correct directory:

```
cd Models/gradient_boosting
```

If you were already in one of the different model directories, then use this 
command to get to the correct directory:

```
cd ../gradient_boosting
```

Now, to run the model, go to the command line and type in either one of these 
lines:

```
python3 gradient_iv.py

python3 gradient_price.py
```

The first line will run the model that predicts the implied volatility, the  
second will predict the mark price, and the third line will predict both. The  
program will return to you three metrics that measure the accuracy of the model,  
the mean sqaured error value, the mean absolute error, and the r2 score. You  
will also get a graph visualizing the error in the results of the model.        

## Viewing Written Report of Project

In order to view the written report of this project as a pdf, first make sure  
you are in the directory with the LaTeX file. Enter these two commands to the   
command line.  

```
cd
cd ML_and_Options
```

Then, install this library using this command:

```
sudo apt install texlive
```

Now, input this command to compile the LaTeX file to a pdf file that you can
read:

```
pdflatex Utilizing_ML_Models_to_Predict_Option_Pricing_and_Implied_Volatility_paper.tex
```

## Viewing Main Project Slides and Side Project Slides

In order to view the main project slides, first make sure you are in the  
correct directory. Enter these two commands to get to the correct directory:  

```
cd
cd ML_and_Options
```

Then input this command to convert the main project slides to a pdf so you can  
view them:

```
soffice --headless --convert-to pdf Utilizing_ML_Models_to_Predict_Option_Pricing_and_Implied_Volatility.odp
```

Finally, you can input this command to convert the side project slides to a pdf  
so you can view them:

```
soffice --headless --convert-to pdf Integral_and_Differential_Calculus.odp
```


