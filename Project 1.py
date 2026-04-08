import datetime

# Store the current time into a variable to be used later during payment
now = datetime.datetime.now()

# ==========================================
# PART 1: USER DATA STRUCTURE
# ==========================================

# --- USER 1 ---
class USER_1:
    def __init__(self, plate, vehicle_type, toll, time):
        self.plate = plate        # Store vehicle plate number
        self.vehicle_type = vehicle_type  # Store vehicle type
        self.toll = toll          # Store target toll gate (A/B/C)
        self.time = time          # Store input time
        self.next = None          # Pointer to next node
        
class LinkedList_1:
    def __init__(self):
        self.head = None # Head of the queue (first node), initially empty

    def append_1(self, plate, vehicle_type, new_toll, time):
        # Create a new node
        new_node = USER_1(plate, vehicle_type, new_toll, time)
        
        # If the list is empty, new node becomes the head
        if self.head is None:
            self.head = new_node 
            return
        
        # If list is not empty, find the last node
        t = self.head 
        while t.next:
            t = t.next
            
        t.next = new_node  # Insert new node at the end
    
    def printlinked1(self):
        i = self.head
        # Loop through and print all nodes
        while i: 
            print("Vehicle plate number:", i.plate, "\nType:", i.vehicle_type, "\nToll gate:", i.toll, "\nInput time:", i.time, "\n")
            i = i.next


    def pay_toll1(self, plate, target_toll):
        # Check if list is empty
        if self.head is None:
            print("No data")
            return

        # Case 1: If the node is at the head
        if self.head.plate == plate:
            self.head = self.head.next 
            
        # Case 2: Node is in middle or end
        A = self.head
        B = self.head.next  
        
        while B:
            if B.plate == plate and B.toll == target_toll:
                # Remove node B from list
                A.next = B.next
                return True
            A = B
            B = B.next
        return False


# --- USER 2 ---
# (Same structure logic as USER 1)
class USER_2:
    def __init__(self, plate, vehicle_type, toll, time):
        self.plate = plate
        self.vehicle_type = vehicle_type
        self.toll = toll
        self.time = time
        self.next = None 
        
class LinkedList_2:
    def __init__(self):
        self.head = None 

    def append_2(self, plate, vehicle_type, new_toll, time):
        new_node = USER_2(plate, vehicle_type, new_toll, time)
        if self.head is None:
            self.head = new_node 
            return
        
        t = self.head 
        while t.next:
            t = t.next  
        t.next = new_node 
    
    def printlinked2(self):
        i = self.head
        while i: 
            print("Vehicle plate number:", i.plate, "\nType:", i.vehicle_type, "\nToll gate:", i.toll, "\nInput time:", i.time, "\n")
            i = i.next 

    def pay_toll2(self, plate, target_toll):
        if self.head is None:
            print("No data")
            return

        if self.head.plate == plate:
            self.head = self.head.next
            
        A = self.head
        B = self.head.next if self.head else None
        while B:
            if B.plate == plate and B.toll == target_toll:
                A.next = B.next 
                return True
            A = B
            B = B.next
        return False


# --- USER 3 ---
# (Same structure logic as USER 1)
class USER_3:
    def __init__(self, plate, vehicle_type, toll, time):
        self.plate = plate
        self.vehicle_type = vehicle_type
        self.toll = toll
        self.time = time
        self.next = None 
        
class LinkedList_3:
    def __init__(self):
        self.head = None 

    def append_3(self, plate, vehicle_type, new_toll, time):
        new_node = USER_3(plate, vehicle_type, new_toll, time)
        if self.head is None:
            self.head = new_node 
            return
        
        t = self.head 
        while t.next:
            t = t.next 
        t.next = new_node 
    
    def printlinked3(self):
        i = self.head
        while i: 
            print("Vehicle plate number:", i.plate, "\nType:", i.vehicle_type, "\nToll gate:", i.toll, "\nInput time:", i.time, "\n")
            i = i.next 

    def pay_toll3(self, plate, target_toll):
        if self.head is None:
            print("No data")
            return

        if self.head.plate == plate:
            self.head = self.head.next
            
        A = self.head
        B = self.head.next if self.head else None
        while B:
            if B.plate == plate and B.toll == target_toll:
                A.next = B.next 
                return True
            A = B
            B = B.next
        return False


# ==========================================
# PART 2: TOLL GATE STRUCTURE
# ==========================================

# --- TOLL A ---
class TOLL_A:
    def __init__ (self, plate, vehicle_type, time, gate):
        self.plate = plate        # Store plate number
        self.vehicle_type = vehicle_type  # Store vehicle type
        self.time = time          # Store entry time
        self.gate = gate          # Gate name (A)
        self.next = None          # Pointer to next node

class LinkedList_A:
    def __init__ (self):
        self.head = None # Head of queue
       
    def printlinkedA(self):
        i = self.head
        while i:
            print("Vehicle plate number:", i.plate, "\nType:", i.vehicle_type, "\nInput time:", i.time, "\n")
            i = i.next

    def append_A(self, plate, vehicle_type, time, gate):
        new_node = TOLL_A(plate, vehicle_type, time, gate)
        if self.head is None:
            self.head = new_node
            return
        
        t = self.head
        while t.next:
            t = t.next
        t.next = new_node
    
    def paid_A(self, plate):
        if self.head is None: return False
            
        # Case 1: remove head
        if self.head.plate == plate:
            i = self.head
            self.head = self.head.next
            return i
    
        # Case 2: remove middle/end
        A = self.head 
        B = self.head.next
        while B:
            if B.plate == plate:
                A.next = B.next
                return B
            A = B
            B = B.next
        return False
    
# --- TOLL B ---
class TOLL_B:
    def __init__(self, plate, vehicle_type, time, gate):
        self.plate = plate              # Store plate number
        self.vehicle_type = vehicle_type  # Store vehicle type
        self.time = time                # Store entry time
        self.gate = gate                # Gate name (B)
        self.next = None                # Pointer to next node

class LinkedList_B:
    def __init__(self):
        self.head = None  # Head of queue
       
    def printlinkedB(self):
        i = self.head
        while i: 
            print("Vehicle plate number:", i.plate, "\nType:", i.vehicle_type, "\nInput time:", i.time, "\n")
            i = i.next 

    def append_B(self, plate, vehicle_type, time, gate):
        # Create new node
        new_node = TOLL_B(plate, vehicle_type, time, gate)
        
        # If empty, set as head
        if self.head is None:
            self.head = new_node 
            return
        
        # Traverse to last node
        t = self.head 
        while t.next:
            t = t.next 
        t.next = new_node 
    
    def paid_B(self, plate):
        # Check if empty
        if self.head is None:
            return False
            
        # Case 1: remove head
        if self.head.plate == plate:
            i = self.head
            self.head = self.head.next
            return i
    
        # Case 2: remove middle or end
        A = self.head
        B = self.head.next
        while B:
            if B.plate == plate:
                A.next = B.next 
                return B
            A = B
            B = B.next
        return False
    
# --- TOLL C ---
class TOLL_C:
    def __init__(self, plate, vehicle_type, time, gate):
        self.plate = plate              # Store plate number
        self.vehicle_type = vehicle_type  # Store vehicle type
        self.time = time                # Store entry time
        self.gate = gate                # Gate name (C)
        self.next = None                # Pointer to next node

class LinkedList_C:
    def __init__(self):
        self.head = None  # Head of queue
       
    def printlinkedC(self):
        i = self.head
        while i: 
            print("Vehicle plate number:", i.plate, "\nType:", i.vehicle_type, "\nInput time:", i.time, "\n")
            i = i.next 

    def append_C(self, plate, vehicle_type, time, gate):
        # Create new node
        new_node = TOLL_C(plate, vehicle_type, time, gate)
        
        if self.head is None:
            self.head = new_node 
            return
        
        t = self.head 
        while t.next:
            t = t.next 
        t.next = new_node 
    
    def paid_C(self, plate):
        if self.head is None:
            return False
            
        # Case 1: remove head
        if self.head.plate == plate:
            i = self.head
            self.head = self.head.next
            return i
    
        # Case 2: remove middle or end
        A = self.head
        B = self.head.next
        while B:
            if B.plate == plate:
                A.next = B.next 
                return B
            A = B
            B = B.next
        return False


# ==========================================
# PART 3: PAYMENT HISTORY STRUCTURE
# ==========================================

class PAID: 
    def __init__ (self, plate, vehicle_type, time, gate):
        self.plate = plate      # Vehicle plate number
        self.vehicle_type = vehicle_type
        self.time = time        # Payment time
        self.gate = gate        # Toll gate location
        self.next = None

class LinkedList_T:
    def __init__(self):
        self.head = None

    def append_T(self, plate, vehicle_type, time, gate):
        # Add payment record to history
        new_node = PAID(plate, vehicle_type, time, gate)
        if self.head is None:
            self.head = new_node 
            return
        
        t = self.head
        while t.next:
            t = t.next 
        t.next = new_node
    
    def print_T(self, plate):
        # Search payment history by plate number
        i = self.head
        found = False
        while i:
            if i.plate == plate:
                print("Vehicle plate:", i.plate, "\nType:", i.vehicle_type, "\nTime:", i.time, "\nGate:", i.gate, "\nSTATUS: PAID\n")
                found = True
            i = i.next
        if not found:
            print("History not found.")



# ==========================================
# PART 4: MAIN PROGRAM (USER INPUT)
# ==========================================

# 1. Initialize objects from each list
user1 = LinkedList_1()
user2 = LinkedList_2()
user3 = LinkedList_3()
Toll_A = LinkedList_A()
Toll_B = LinkedList_B()
Toll_C = LinkedList_C()
Paid = LinkedList_T()

# --- USER 1 INPUT ---
# Loop 1 time for User 1 input
for i in range(1):
    print("USER 1")
    plate_input = str(input("ENTER PLATE NUMBER: "))
    type_input = str(input("ENTER VEHICLE TYPE: "))
    
    # Input 3 toll routes for the same vehicle
    for j in range(3):
        toll_input = str(input("ENTER TOLL GATE (A/B/C): "))
        time_input = datetime.datetime.now() 
        
        # Add to User 1 queue
        user1.append_1(plate_input, type_input, toll_input, time_input)
    
        # At the same time, add to corresponding toll gate
        if toll_input == "A":
            Toll_A.append_A(plate_input, type_input, time_input, toll_input)
        if toll_input == "B":
            Toll_B.append_B(plate_input, type_input, time_input, toll_input)
        if toll_input == "C":
            Toll_C.append_C(plate_input, type_input, time_input, toll_input)


# --- USER 2 INPUT ---
for i in range(1):
    print("\nUSER 2")
    plate_input = str(input("ENTER PLATE NUMBER: "))
    type_input = str(input("ENTER VEHICLE TYPE: "))
    
    for j in range(3):
        toll_input = str(input("ENTER TOLL GATE (A/B/C): "))
        time_input = datetime.datetime.now() 
        
        user2.append_2(plate_input, type_input, toll_input, time_input)
    
        if toll_input == "A":
            Toll_A.append_A(plate_input, type_input, time_input, toll_input)
        if toll_input == "B":
            Toll_B.append_B(plate_input, type_input, time_input, toll_input)
        if toll_input == "C":
            Toll_C.append_C(plate_input, type_input, time_input, toll_input)


# --- USER 3 INPUT ---
for i in range(1):
    print("\nUSER 3")
    plate_input = str(input("ENTER PLATE NUMBER: "))
    type_input = str(input("ENTER VEHICLE TYPE: "))
    
    for j in range(3):
        toll_input = str(input("ENTER TOLL GATE (A/B/C): "))
        time_input = datetime.datetime.now()  
        
        user3.append_3(plate_input, type_input, toll_input, time_input)
        
        if toll_input == "A":
            Toll_A.append_A(plate_input, type_input, time_input, toll_input)
        if toll_input == "B":
            Toll_B.append_B(plate_input, type_input, time_input, toll_input)
        if toll_input == "C":
            Toll_C.append_C(plate_input, type_input, time_input, toll_input)


# ==========================================
# PART 5: DISPLAY DATA BEFORE PAYMENT
# ==========================================

print("\n=== USER 1 ===")
user1.printlinked1()

print("\n=== USER 2 ===")
user2.printlinked2()

print("\n=== USER 3 ===")
user3.printlinked3()

print("\n=== TOLL GATE A ===")
Toll_A.printlinkedA()

print("\n=== TOLL GATE B ===")
Toll_B.printlinkedB()

print("\n=== TOLL GATE C ===")
Toll_C.printlinkedC()


# ==========================================
# PART 6: TOLL PAYMENT PROCESS
# ==========================================

# --- TOLL A PAYMENT ---
print("\n=== TOLL A ===")
plate = input("ENTER PLATE NUMBER: ")

payment = Toll_A.paid_A(plate)
if payment:
    print(plate, "-", "SUCCESSFULLY PAID AT GATE A AT", now, "WIB")

    # Remove toll "A" from user queues
    user1.pay_toll1(plate, "A")
    user2.pay_toll2(plate, "A")
    user3.pay_toll3(plate, "A")

    # Save to payment history
    Paid.append_T(payment.plate, payment.vehicle_type, payment.time, payment.gate)
else:
    print("Plate number not found at Gate A")


# --- TOLL B PAYMENT ---
print("\n=== TOLL B ===")
plate = input("ENTER PLATE NUMBER: ")

payment = Toll_B.paid_B(plate)
if payment:
    print(plate, "-", "SUCCESSFULLY PAID AT GATE B AT", now, "WIB")

    user1.pay_toll1(plate, "B")
    user2.pay_toll2(plate, "B")
    user3.pay_toll3(plate, "B")

    Paid.append_T(payment.plate, payment.vehicle_type, payment.time, payment.gate)
else:
    print("Plate number not found at Gate B")


# --- TOLL C PAYMENT ---
print("\n=== TOLL C ===")
plate = input("ENTER PLATE NUMBER: ")

payment = Toll_C.paid_C(plate)
if payment:
    print(plate, "-", "SUCCESSFULLY PAID AT GATE C AT", now, "WIB")

    user1.pay_toll1(plate, "C")
    user2.pay_toll2(plate, "C")
    user3.pay_toll3(plate, "C")

    Paid.append_T(payment.plate, payment.vehicle_type, payment.time, payment.gate)
else:
    print("Plate number not found at Gate C")


# ==========================================
# PART 7: DISPLAY DATA AFTER PAYMENT
# ==========================================

print("\n=== RESULT AFTER PAYMENT PROCESS ===")

print("\n=== USER 1 ===")
user1.printlinked1()

print("\n=== USER 2 ===")
user2.printlinked2()

print("\n=== USER 3 ===")
user3.printlinked3()

print("\n=== TOLL GATE A ===")
Toll_A.printlinkedA()

print("\n=== TOLL GATE B ===")
Toll_B.printlinkedB()

print("\n=== TOLL GATE C ===")
Toll_C.printlinkedC()
        

# ==========================================
# PART 8: SEARCH PAYMENT HISTORY
# ==========================================

print("\n=== LIST OF PAID VEHICLES ===")
plate = str(input("ENTER PLATE NUMBER TO SEARCH: "))
Paid.print_T(plate)