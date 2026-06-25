import functions_framework


@functions_framework.http
def hello(request):
    name = request.args.get("name", "World")
    return f"Hello, {name}! This is a GCP Cloud Function.", 200
