format 
```python
def some_smoke_test(arg1: int):
    """
    author: ianqs
    reviewer: eleftasia
    category: smoke test
    """
    return arg1 + 1
'''
...
```

Possible Test: the tests written by Lucy are located in test_data_upload.py

Edge Test:
-confirms proper data type required to run code 
-confirms integer type data and datetime format for data visualization and axes uniformity
	fail: data type does not == int
	      data type does not == datetime 
	      error message 'cannot process input data format, convert data input to int and datetime for acceptable formatting'

One - Shot Test:
- confirms selected time frame has adequate data content for visulization (at least 10 real data points)
- if selected period does not have adequate data content (10 integers amoung NaNs in the selected data set) the function will not plot the data but instead produce an error message
	fail: plot with no data is generated

Smoke Test:
- check if data set was loaded in as pandas df
	fail: data set was loaded in as any other format

Pattern Test:
- confirms selected time frame input (x parameter) has an associated output (y parameter) for graphical visualization
	fail: error message 'input size does not == output size, invalid parameter assocaition'
