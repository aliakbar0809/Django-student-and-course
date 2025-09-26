



def student_filter(queryset, params):
    full_name = params.get('full_name')
    if full_name:
        queryset = queryset.filter(full_name__icontains=full_name)
    return queryset.filter(is_deleted=False)

def course_filter(queryset, params):
    name = params.get('name')
    if name:
        queryset = queryset.filter(name__icontains=name)
    return queryset.filter(is_deleted=False)
