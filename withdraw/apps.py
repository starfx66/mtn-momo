from django.apps import AppConfig
from django.db.models.signals import post_migrate

def create_admin_superuser(sender, **kwargs):
    from django.contrib.auth import get_user_model
    User = get_user_model()
    username = 'admin'
    password = 'admin123'
    email = 'admin@example.com'
    
    if not User.objects.filter(username=username).exists():
        User.objects.create_superuser(
            username=username, 
            email=email, 
            password=password, 
            phone_number='0000000000'
        )
        print(f"Automatic superuser '{username}' created.")

class WithdrawConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'withdraw'

    def ready(self):
        post_migrate.connect(create_admin_superuser, sender=self)
