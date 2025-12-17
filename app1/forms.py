from django import forms
from .models import TipoMascota, Mascota, Persona, PostMascota
from datetime import date

class TipoMascotaForm(forms.ModelForm):
    class Meta:
        model = TipoMascota
        fields = ['nombre', 'descripcion']

        widgets = {
            'nombre': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. Perro'
            }),
            'descripcion': forms.Textarea(attrs={
                'class':'form-control',
                'placeholder':'Ej. Mascotas caninas de todas las razas',
                'rows':3
            }) 
        }

        labels = {
            'nombre':'Nombre del tipo',
            'descripcion': 'Descripcion'
        }

    def clean_nombre(self):
        nombre = self.cleaned_data.get('nombre')
        if not nombre or nombre.strip() == '':
            raise forms.ValidationError("El nombre no puede estar vacio")
        if TipoMascota.objects.filter(nombre__iexact=nombre.strip()).exists():
            raise forms.ValidationError("Este tipo de mascota ya existe")
        return nombre.strip()
    
    def clean(self):
        cleaned = super().clean()
        nombre = cleaned.get('nombre')
        descripcion = cleaned.get('descripcion')
        if nombre and descripcion and nombre.strip().lower() == descripcion.strip().lower():
            raise forms.ValidationError("El nombre y la descripcion no pueden ser iguales")
        return cleaned
    
    
    
    
    """
        =========================================================
         SECCIÓN: CREAR EL FORMULARIO PostMascotaForm
         ---------------------------------------------------------
         TODO: Crear el formulario con los campos indicados
        =========================================================
    """


class PostMascotaForm(forms.ModelForm):

    class Meta:
        model = PostMascota
        fields = ['titulo', 'descripcion', 'fecha_post', 'foto']

        widgets = {
            'titulo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ej. Actividades de mi mascota'
            }),
            'descripcion': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Añade una descripción... (mínimo 20 caracteres)',
                'rows': 3
            }),
            'fecha_post': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
            'foto': forms.ClearableFileInput(attrs={
                'class': 'form-control'
            }),
        }

        labels = {
            'titulo': 'Título del post',
            'descripcion': 'Descripción',
            'fecha_post': 'Fecha de publicación',
            'foto': 'Imagen'
        }

    # Validar min 20 caracteres
    def clean_descripcion(self):
        descripcion = self.cleaned_data.get('descripcion')

        if not descripcion or len(descripcion.strip()) < 20:
            raise forms.ValidationError(
                "La descripción debe tenermás de 20 caracteres"
            )

        return descripcion.strip()

    # Validar fecha no mayor a la actual
    def clean_fecha_post(self):
        fecha = self.cleaned_data.get('fecha_post')

        if fecha and fecha > date.today():
            raise forms.ValidationError(
                "La fecha no puede ser mayor a la fecha actual"
            )

        return fecha