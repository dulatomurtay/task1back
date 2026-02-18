import os

TEMPLATES_DIR = 'views'

def render_template(template_name, **context):
    template_path = os.path.join(TEMPLATES_DIR, template_name)
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            content = f.read()
    except FileNotFoundError:
        return f"Template {template_name} not found."

    for key, value in context.items():
        placeholder = '{{' + key + '}}'
        content = content.replace(placeholder, str(value))
    return content