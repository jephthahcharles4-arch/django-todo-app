import json 
from django.http import JsonResponse 
from django.views.decorators.csrf import csrf_exempt 
from .models import Task 

@csrf_exempt
def task_list(request):
    if request.method == "GET":
        tasks = Task.objects.all()

        data = []

        for task in tasks: 
            data.append({
                 "id": task.id,
                 "title": task.title, 
                 "description": task.description,
                 "completed": task.completed 
        })

        return JsonResponse(data, safe=False) 
    if  request.method == "POST":
         data = json.loads(request.body)

         task = Task.objects.create(
              title=data["title"],
             description=data["description"],
             completed=data.get("completed", False)


    )

         return JsonResponse({
             "id": task.id,
            "title": task.title,
             "description": task.description, 
             "completed": task.completed, 
        
    },status=201) 

# Create your views here.
