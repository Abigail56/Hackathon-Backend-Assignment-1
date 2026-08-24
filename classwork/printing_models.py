import printing_functions

print("Approach 1: import module_name")
unprinted_designs = ["phone case", "robot pendant", "dodecahedron"]
completed_models = []
printing_functions.print_models(unprinted_designs, completed_models)
printing_functions.show_completed_models(completed_models)