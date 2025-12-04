from django.shortcuts import render

# Create your views here.
from student_app.models import StudentModel

from django.views.generic import View,CreateView

class CreateView(View):

    def get(self,request):

        
    
        return render(request,"add_stud.html",)
    
    def post(self,request):

        print(request.POST)

        StudentModel.objects.create(name=request.POST.get('sname'),
                                    
                                    roll_no=request.POST.get("rollno"),
                                    dept=request.POST.get("dept"),

                                    email=request.POST.get("email"),
                                    marks=request.POST.get('marks'))
                                        

        
            
        return render(request,"add_stud.html",)
    
class viewStudent(View):

    def get(self,request):  

        data=StudentModel.objects.all()

        return render(request,"view.html",{'data':data})
    
class updatestudent(View):

    def get(self,request,**kwargs):

        update_id=kwargs.get('pk')

        data=StudentModel.objects.get(id=update_id)

        return render(request,"update.html",{'data':data})
    
    def post(self,request,**kwargs):

        update_id=kwargs.get('pk')

        data=StudentModel.objects.get(id=update_id)

        print(request.POST)

        name=request.POST.get('sname')
                                    
        roll_no=request.POST.get("rollno")
        dept=request.POST.get("dept")

        email=request.POST.get("email")
        marks=request.POST.get('marks')

        data.save()

        return render(request,"update.html")
                                        
class deletestudent(View):

    def get(self,request,**kwargs):

        delete_id=kwargs.get('pk')

        data=StudentModel.objects.get(id=delete_id)

        data.delete()

        return render(request,"add_stud.html")
    
class retrievestudent(View):
    def get(self,request,**kwargs):

        retrieve_id=kwargs.get('pk')

        data=StudentModel.objects.get(id=retrieve_id)

        

        return render(request,"retrieve.html",{'data':data})

    




        


                                                                
                                                        

                                                                
                                                                

        
                                                                
        