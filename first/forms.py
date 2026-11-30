from django import forms

from .models import Article


class ArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'content', 'views']


        # Валідація форми
    def clean(self):
        cleaned_data = super().clean()
        
        article_title = cleaned_data.get('Article_title')
        article_content = cleaned_data.get('Article_content')
        
        # Перевірка довжини імені
        if len(article_title) < 3:
            self.add_error('article_title', "Ім'я має містити мінімум 3 символи")
        
        # Перевірка довжини відгуку
        if len(article_content) < 20:
            self.add_error('article_content', "Відгук має містити мінімум 20 символів")
        
        return cleaned_data

