from rest_framework import serializers
from .models import Post

class PostSerializer(serializers.ModelSerializer):
    # Author name-ah string-ah kaata (Day 5 feature)
    author = serializers.ReadOnlyField(source='author.username')

    class Meta:
        model = Post
        fields = ['id', 'title', 'content', 'author', 'created_at']

    # Day 2: Title validation (Minimum 5 characters)
    def validate_title(self, value):
        if len(value) < 5:
            raise serializers.ValidationError("Title romba chinathaa iruku!")
        return value