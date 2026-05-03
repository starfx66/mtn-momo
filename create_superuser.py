import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'airtel_project.settings')
django.setup()

from withdraw.models import CustomUser

username = 'admin'
password = 'admin123'
phone_number = '00000000' # Placeholder for superuser

if not CustomUser.objects.filter(username=username).exists():
    CustomUser.objects.create_superuser(
        username=username,
        password=password,
        phone_number=phone_number,
        first_name='Admin'
    )
    print(f"Superuser '{username}' created successfully.")
else:
    user = CustomUser.objects.get(username=username)
    user.set_password(password)
    user.is_superuser = True
    user.is_staff = True
    user.save()
    print(f"Superuser '{username}' updated successfully.")
