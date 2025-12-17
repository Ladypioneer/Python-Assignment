class Node:
     def__init__(self,students_info):
Self.students_info=student_info
self.next=None


class LinkedList:
     def__init__(self)
     self.head=None
     def append(self,student_info):
          new_node=Node(student_info)
          if not self.head:
               self.head=new_node
               return
          last_node=self.head
          while last_node.next:
               last_node=last_node.next
               last_node.next=new_node
               def display(self):
                    current=self.head
                    while current:
                         print(current.student_info)
                         current=current.next






students_list =LinkedList()
students_list.append({
    'Name':'Mary Kanyiva',
    'Admission_Number':'CIM/00678/024',
    'Grades':{'unit1':C,'unit2':A,'unit3':C,'unit4':A}
})
students_list.append({
    'Name':'Mercy Muthoki',
    'Admission_Number':'CIM/00056/024',
    'Grades':{'unit1':B,'unit2':B,'unit3':C,'unit4':A}
})
students_list.append({
    'Name':'Esther Mueni',
    'Admission_Number':'CIM/00167/024',
    'Grades':{'unit1':A,'unit2':A,'unit3':C,'unit4':A}
})
students_list.append({
    'Name':'Ruth Mumbe',
    'Admission_Number':'CIM/00145/024',
    'Grades':{'unit1':B,'unit2':A,'unit3':B,'unit4':A}
})
students_list.append({
    'Name':'Boniface Mutua',
    'Admission_Number':'CIM/00928/024',
    'Grades':{'unit1':B,'unit2':B,'unit3':B,'unit4':B}
})
n=Node("Test")
 
print("Students Info",students_list)