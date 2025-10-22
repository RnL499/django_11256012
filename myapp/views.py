from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

def whoamI_view(request):
    return HttpResponse("""
        <h1>台北商業大學</h1>
        <h2>五專資管科</h2>
        <p>11256012</p>
        <p>魏銥霈</p>
    """)
