from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import DatabaseConnection
from django.http import JsonResponse
import json

@login_required
def dashboard_home(request):
    # Guard: superuser may not have a tenant
    if not request.user.tenant:
        from django.contrib import messages
        messages.error(request, 'Your account is not linked to an organisation. Please register normally.')
        return redirect('landing_home')

    connections = DatabaseConnection.objects.filter(tenant=request.user.tenant)
    
    if request.method == 'POST':
        name = request.POST.get('name')
        db_type = request.POST.get('db_type')
        connection_string = request.POST.get('connection_string')
        
        DatabaseConnection.objects.create(
            tenant=request.user.tenant,
            name=name,
            db_type=db_type,
            connection_string=connection_string
        )
        return redirect('dashboard_home')
        
    return render(request, 'dashboards/home.html', {'connections': connections})

@login_required
def dashboard_agent(request, connection_id):
    connection = get_object_or_404(DatabaseConnection, id=connection_id, tenant=request.user.tenant)
    schema_info = "Unable to fetch schema."
    try:
        from langchain_community.utilities.sql_database import SQLDatabase
        db = SQLDatabase.from_uri(connection.connection_string)
        schema_info = db.get_table_info()
    except Exception as e:
        schema_info = f"Could not connect to database or fetch schema: {e}"
        
    return render(request, 'dashboards/agent.html', {
        'connection': connection,
        'schema_info': schema_info
    })

@login_required
def query_agent(request, connection_id):
    """
    API Endpoint for the LangGraph agent
    """
    if request.method != 'POST':
        return JsonResponse({'error': 'Only POST allowed'}, status=405)
        
    connection = get_object_or_404(DatabaseConnection, id=connection_id, tenant=request.user.tenant)
    tenant = request.user.tenant

    # Enforce 3-query limit for free users
    if not tenant.is_active_subscription and tenant.query_count >= 3:
        return JsonResponse({
            'error': 'Usage limit reached. You have used your 3 free queries. Please upgrade to a paid plan to continue using DataPilot.',
            'limit_reached': True
        }, status=403)
    
    try:
        data = json.loads(request.body)
        query = data.get('query')
        
        if not query:
            return JsonResponse({'error': 'No query provided'}, status=400)
            
        from agent.graph import run_agent
        
        # We pass the user's query and the specific connection string for their tenant
        result = run_agent(query, connection.connection_string)

        # If query was successful, increment the count for the tenant
        if 'error' not in result:
            tenant.query_count += 1
            tenant.save()
        
        return JsonResponse(result)
        
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)
