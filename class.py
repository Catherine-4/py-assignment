# self.name etc are the properties of the class while the values e.g name etc are the arguements
# function __init__ is a special method we use as a constructor(giving a value)
# the first parameter e.g self is  used to identify the property,xtics,attribute,features of a class. and also links parameters to class xtics.

class School:
    def __init__(self,name,address,principal,num_students,num_teachers,motto,uniformcolor):
        self.name = name
        self.address =address
        self.principal= principal
        self.num_students = num_students
        self.num_teachers = num_teachers
        self.motto = motto
        self.uniformcolor = uniformcolor
school1 = School('python breakers','mukono','Ozzy',25,3,'united we stand','white')


class Student:
    def __init__(self,name,age,course,track,student_id,address,email,fees):
        self.name = name
        self.age = age
        self.course = course
        self.track = track
        self.student_id = student_id
        self.address = address
        self.email = email
        self.fees = fees
student = Student('becky',20,'software engineering','javascript',10,'groundbreaker','becky@gmail.com',2000000)


class Book:
    def __init__(self,title,author,chapters,publisher,available_copies,sold_copies,genre):
        self.title = title
        self.author = author
        self.chapters = chapters
        self.publisher = publisher
        self.available_copies = available_copies
        self.sold_copies = sold_copies
        self.genre = genre
book1 = Book('python breakers','cathie',25,'naomi',3,52,'mystery')


class Teacher:
    def __init__(self,name,subject,employee_id,age,email,experience_years,status,course_unit):
        self.name = name
        self.subject = subject
        self.employee_id = employee_id
        self.age = age
        self.email = email
        self.experience_years = experience_years
        self.status = status
        self.course_unit = course_unit
teacher1 = Teacher('maria','python',305,25,'maria@gamil.com','3 years','married','django templating')


class Hotel:
    def __init__(self,name,location,menu,num_employees,rating,pool,num_rooms):
        self.name = name
        self.location = location
        self.menu = menu
        self.num_employees = num_employees
        self.pool = pool
        self.num_rooms = num_rooms
        self.rating = rating
hotel1 = Hotel('white stars','kampala','pizza',25,'True',30,'5 stars')      


class Movie:
    def __init__(self,title,producer,director,actor,genre,duration_period,release_year,rating):
        self.title = title
        self.producer = producer
        self.director = director
        self.actor = actor
        self.genre = genre
        self.duration_period = duration_period
        self.release_year = release_year
        self.rating = rating
movie1 = Movie('The Coder','Simba','Blessing','Becky','action','1 hour',2025,'5 stars')        


class Bankaccount:
    def __init__(self,owner,account_num,type,balance,pin,branch,status,currency,interest_rate):
        self.owner = owner
        self.account_num = account_num
        self.type = type
        self.balance = balance
        self.pin = pin
        self.branch = branch
        self.status = status
        self.currency = currency
        self.interest_rate = interest_rate
account1 = Bankaccount('cathie',105,'savings',100000,1234,'kampala','active','dollars',5.7)        
