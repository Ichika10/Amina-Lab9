from django.shortcuts import render
from django.http import HttpResponse


def main_page(request):
    return render(request, 'myapp/main.html')


def biography(request):
    return render(request, 'myapp/bio.html')


def portfolio_item(request, num):
    context = {'num': num}
    return render(request, 'myapp/portfolio.html', context)


def system_info(request):
    ip_addr = request.META.get('REMOTE_ADDR', 'анықталмады')
    agent = request.META.get('HTTP_USER_AGENT', 'анықталмады')

    if 'Windows' in agent:
        os_info = 'Windows'
    elif 'Linux' in agent:
        os_info = 'Linux'
    elif 'Mac' in agent:
        os_info = 'MacOS'
    else:
        os_info = 'Анықталмады'

    if 'Chrome' in agent and 'Edg' not in agent:
        browser_info = 'Google Chrome'
    elif 'Firefox' in agent:
        browser_info = 'Mozilla Firefox'
    elif 'Edg' in agent:
        browser_info = 'Microsoft Edge'
    elif 'Safari' in agent:
        browser_info = 'Safari'
    else:
        browser_info = 'Анықталмады'

    html = f"""<!DOCTYPE html>
<html>
<head><title>Жүйе туралы</title></head>
<body>
    <h2>Пайдаланушы туралы жүйелік мәліметтер</h2>
    <ul>
        <li>IP мекенжайы: {ip_addr}</li>
        <li>Операциялық жүйе: {os_info}</li>
        <li>Браузер: {browser_info}</li>
        <li>User-Agent: {agent}</li>
    </ul>
    <a href="/">Артқа қайту</a>
</body>
</html>"""
    return HttpResponse(html)
