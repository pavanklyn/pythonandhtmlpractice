is_developer=True
position=str(input("Enter the position  "))
if(is_developer):
        if position == "frontend_developer":
                print("You are a frontend developer")
        elif position == "backend_developer":
                print("You are a backend developer")
        elif position == "fullstack_developer":
                print("You are a fullstack developer")
else:
        print("Position not recognized")
