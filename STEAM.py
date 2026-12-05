import time
def buying(store, library):
	user=input("Enter a name: ").lower()
	if user in store:
		store.remove(user)
		library.insert(3, user)
		print("Wait...")
		time.sleep(2)
		print(f"\n{succes}")
	else:
		print("Not Found")

def deleting(store, library):
	for x in library:
		print(x)
	user=input("Delete: ")
	if user in library:
		library.remove(user)
		store.insert(3, user)
		print("Deleting...")
		time.sleep(2)
		print(f"\n{trash}")
	else:
		print("Not Found")

def paying(balance):
	pay=float(input("Paying $"))
	balance+=pay
	print("Wait...")
	time.sleep(2)
	print(f"\n{pay_succes}")
	return balance

pay_succes=("\n---------------\nSuccessfully!\nEnter '5' to see Balance\n---------------")
balance=0
trash=("\nGame deleted Succesfully")
succes = "\n~~~~~~~~~\nGame added in Library\nEnter '3' to see\n~~~~~~~~~"
library=["\n", "STEAM LIBRARY", "---------", "rust", "cs2", "---------"]
store=["\n", "STEAM STORE", "----------", "minecraft","mario","pubg", "----------"]
print("\n-----------\n   STEAM\n-----------")
while True:
	print("\n___________________\nChoices:\n1. Buy a game\n2. Delete a game\n3. Show the library\n4. Show the Store\n5. Show Balance\n6. Add to Pay\n7. Exit\n___________________ ")
	try:
		user=int(input("\nChoice : "))
	except ValueError:
		print("\nEnter a number")
		continue
	if user==1:
		buying(store, library)
	elif user ==2:
		deleting(store, library)
	elif user ==3:
		for x in library:
			print(x)
	elif user==4:
		for x in store:
			print(x)
	elif user==5:
		print(f"Your Balance ${balance}")
	elif user==6:
		balance = paying(balance)
	elif user==7:
		print("--->Exiting...")
		time.sleep(3)
		print("\n--->Exited")
		break
	else:
		print('INVALID CHOICE')