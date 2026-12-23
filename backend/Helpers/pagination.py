from rest_framework.pagination import PageNumberPagination


class BasePagination(PageNumberPagination):
    page_size_query_param = "page_size"


class SmallPagination(BasePagination):
    page_size = 10
    max_page_size = 25


class MediumPagination(BasePagination):
    page_size = 25
    max_page_size = 100


class LargePagination(BasePagination):
    page_size = 100
    max_page_size = 500