from django.shortcuts import render
from .models import PostgresCommands

def home(request):
    variable={
        'x': ['name1', 'name2', 'name3']
    }
    
   
    return render(request, 'home.html', variable)
'''
def postgres_commands(request):
    # Fetch all rows from the postgres_commands table
    all_commands = PostgresCommands.objects.all()
    return render(request, 'postgres_commands.html',{'commands': all_commands} )
    '''

# Create your views here.

def postgres_commands(request):
    # Fetch all rows from the postgres_commands table
    all_commands = PostgresCommands.objects.all()
    
    # Bundle the data into a single context dictionary variable
    context = {
        'commands': all_commands
    }
    
    # Pass just that single word at the end
    return render(request, 'postgres_commands.html', context)