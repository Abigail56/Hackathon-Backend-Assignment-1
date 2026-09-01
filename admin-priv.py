from foundation_class import Admin
from foundation_class import priviledge
from foundation_class import show_priviledge

admin = Admin("Abigail", "Chukwu", age=27, gender="female", height=170, weight=80)
admin.describe_user()
admin.greet_user()
admin.Priviledges.show_priviledges()
