#!/usr/bin/env python
# coding: utf-8

# # Python Performance Comparison
# 
# Comparing list comprehension and for loop using %timeit.

# In[2]:


numbers = list(range(10000))
print(len(numbers))


# ## Notebook vs Python File
# 
# 1. Jupyter Notebook is useful for data analysis and experiments.
# 2. It allows us to run code cell by cell and view outputs.
# 3. Python files are useful for automation and application development.
# 4. Python files are suitable for reusable code and production applications.

# In[3]:


# Measuring list comprehension performance
get_ipython().run_line_magic('timeit', '[n ** 2 for n in numbers]')


# In[4]:


get_ipython().run_cell_magic('timeit', '', 'result = []\n\nfor n in numbers:\n    result.append(n ** 2)\n')


# ## Conclusion
# 
# List comprehension took 715 microseconds, while the for loop took 838 microseconds.
# 
# List comprehension used approximately 14.7% less execution time and performed better in this test.
