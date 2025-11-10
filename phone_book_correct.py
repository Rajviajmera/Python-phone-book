#structe of programm
print("--------- wellcom to phone book ---------")
print("============ enter your contact ============")


#add the contact
master_list=[]
def add_contact():
	name=input("enter contact name:")
	email=input("enter contact email:")
	phone=input("enter contact phone:")
	entry=[name,email,phone]
	master_list.append(entry)
	print("contact added successfully")
	print(master_list)
	#show_contact(master_list)
	print("  ")
	print("================================================")
	print(" ")
#show contact
def show_contact(x):
	print("name:",x[0])
	print("email:",x[1])
	print("phone:",x[2])

def show_all_contcat():
	for i in master_list:
		show_contact(i)

#search the contact
def search_contact(x):
	pass

#update the contact
def update_contact():
	pass


#delete the contact
def delete_contact():
	pass


#contition
Run=True
while Run:
	choice=int(input("enter 1 for adding new contact\nenter 2 for search\nenter 3 for update contact\nenter 4 for delete contact\nenter 5 for show_all_contcat\nenter a valid choice: "))
	if choice==1:
		add_contact()
	elif choice==2:
		search_contact()
	elif choice==3:
		update_contact()
	elif choice==4:
		delete_contact()
	elif choice==5:
		show_all_contcat()
	else:
		print("invalid choice")
	user_choice=input("enter y to continue and n to stop: ")	
	if user_choice=="n" or user_choice=="N":
		Run=False
	else:
		Run=True

