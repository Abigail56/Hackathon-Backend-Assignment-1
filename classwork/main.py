# --- Approach 1: import module_name -----------------------------------
import printing_functions

print("Approach 1: import module_name")
unprinted_designs = ["phone case", "robot pendant", "dodecahedron"]
completed_models = []
printing_functions.print_models(unprinted_designs, completed_models)
printing_functions.show_completed_models(completed_models)


# --- Approach 2: from module_name import function_name -----------------
from printing_functions import print_models, show_completed_models

print("\nApproach 2: from module_name import function_name")
unprinted_designs = ["phone case", "robot pendant", "dodecahedron"]
completed_models = []
print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)


# --- Approach 3: from module_name import function_name as fn -----------
from printing_functions import print_models as pm
from printing_functions import show_completed_models as scm

print("\nApproach 3: from module_name import function_name as fn")
unprinted_designs = ["phone case", "robot pendant", "dodecahedron"]
completed_models = []
pm(unprinted_designs, completed_models)
scm(completed_models)


# --- Approach 4: import module_name as mn -------------------------------
import printing_functions as pf

print("\nApproach 4: import module_name as mn")
unprinted_designs = ["phone case", "robot pendant", "dodecahedron"]
completed_models = []
pf.print_models(unprinted_designs, completed_models)
pf.show_completed_models(completed_models)


# --- Approach 5: from module_name import * ------------------------------
from printing_functions import *

print("\nApproach 5: from module_name import *")
unprinted_designs = ["phone case", "robot pendant", "dodecahedron"]
completed_models = []
print_models(unprinted_designs, completed_models)
show_completed_models(completed_models)