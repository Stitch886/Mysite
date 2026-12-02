from django.contrib import admin

# allauth 已自动注册 SocialAccount / SocialApp，这里保留占位以便后续扩展站主安全审计视图
admin.site.enable_nav_sidebar = True
