from django.db import models
from django.contrib.auth.models import User # Importe o modelo user

# Create your models here.
class Administrador(models.Model):
    # Este campo cria relação de 'um para um' com o modelo User do Django
    # Cada Administrador ESTÁ LIGADO a um único User
    # A classe administrador seria uma classe especializada do User
    # Usando OneToOneField, garantimos que cada usuário tenha no máximo um administrador associado
    # models.CASCADE garante que se o usuário for deletado, o administrador também será
    user = models.OneToOneField(User, on_delete=models.CASCADE, primary_key=True)

    # Campos adicionais para o Administrador
    cpf = models.CharField(max_length=11, unique=True)
    data_nascimento = models.DateField()

    # O campo de nome e email já existem no modelo User, então não precisa repetir.
    # E o mais importante: A SENHA será gerenciada pelo modelo User do Django

    def __str__(self):
        return self.user.username
