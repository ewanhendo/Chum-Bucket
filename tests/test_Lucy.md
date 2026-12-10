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

synopsus of tests:
    code for tests written by Lucy located in test_data_upload.py

Edge Test:
- tests that file was uploaded using proper format (.csv)
    fail: any other file format was input - push error message telling user to upload .csv file

One - Shot Test:
- confirms that function selected proper columns for manipulation 
    fail: a number of columns other than 3 was selected for manipulation

Smoke Test:
- check if data set was loaded in as pandas df
	fail: data set could not be loaded

Pattern Test:
- check that no data was lost in transformation
    fail: rows of df do not equal rows of input .csv
