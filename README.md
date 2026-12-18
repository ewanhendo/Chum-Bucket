# Chum-Bucket
Final project for CSE 583. This package is built to visualize plankton and American Shad population dynamics. It was designed for the Lake Washington Plankton data set (cladocerans.csv) and USGS shad data (muckleshoot_shad.csv), both of which can be found in the data folder. Additionally, users can upload their own data sets -see example_date_set - and visualize the relationship between American Shad and dominate plankton species. It currently produces plots for plankton and shad populations, species composition of plankton, calculates average density of plankton species, and adapts user provided datasets for integration with plotting functions.

## Intended Audience:
This package is intended for anyone interested in visualize this data. This is primarily targeted towards researchers and students who may be interested in visualizing these data sets or their own data. We wanted to make it highly customizable to allow users to import their data and manipulate the plots to fit their needs. We also hope that it is accessible to more general users curious about learning more about this data and plankton!

## How to Install the Package:
In your preferred terminal, clone the Chum-Bucket repo using the github link or SSH key. Install the package with 'conda install chumbucket'. Active the environment by calling 'conda activate chumbucket'. Access various libraries and data sources with 'ls' and 'cd <filename>' to move through the repo and explore functions. To run functions, make sure the chumbucket environment is active, and then call your desired function using import <function name> from chumbucket. According to the associated docstrings, provide your selected inputs, and run the function with 'python <function name>'. Enjoy exploring!

## A Simple Example:  
The simplest way to use this package is to use the provided data set from Lake Washington. This can be found in the data folder and used to run our three main functions that produce data visualization: avg_density, pop_comp_plot, and shad_function. In each of these functions you can mess around with the time series and species of focus. If you are looking to import you own data, you can use the load_user_data function to bring in your own data set.

## Contributers: 
Ewan Henderson, University of Washington, QERM, email: ewanh@uw.edu\
contribution: Designed, built, and wrote tests for the pop_comp_plot function, and wrote its associated component.

Katie Hippe, University of Washington, QERM, email: kahippe@uw.edu\
contribution:

Izzy Pentony, University of Washington, QERM, email: ipentony@uw.edu\
contribution: Designed, built, and wrote tests for the avg_density function, and wrote its associated component.

Lucy Hegenderfer, University of Washington, CEE, email: lucyh26@uw.edu\
contribution: Designed, built, and wrote tests for the load_user_data function, and wrote its associated component. Created example_user_data documents for practical implementation of uploaded data set.

## Use of Generative AI:
AI was used to assist in the coding of this project. Primarily this was for task such as bug fixes and syntax formatting. AI guided code build of load_user_data function, for example, in which the inputs, outputs, and goal of the function was provided in the prompt, requesting the chatbot provide a list of steps to build the function. Then google, Stack Overflow, and course curriculum were leveraged (by a human!) to build the code, and after AI helped with formatting and debugging. All creative originality, components, and written text in the repo is human generated!
