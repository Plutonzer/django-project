from django import forms



class UsernameForm(forms.Form):
    username = forms.CharField(
        label='Username',
        required=True,
        max_length=12,
        error_messages={"required": "Please enter a valid username"},
    )

    def clean_username(self):
        username = self.cleaned_data["username"]

        if username.lower() == "admin":
            raise forms.ValidationError("Please enter a valid username")

        return username

