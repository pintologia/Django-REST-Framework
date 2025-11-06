from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination, CursorPagination

#they only work with viewset or generic view classes

class WatchlistPagination(PageNumberPagination):
    
    page_size=10
    
    # by default the name is page "http://localhost:8000/watch/list-search/?page=2"
    #to change...
    page_query_param ='p'
    
    #to load according to our own requirement we use:
    page_size_query_param ='size'
    
    #even though the user can input de size, we can use a limit:
    max_page_size=10
    
    #so user can go directly to the last page by passing /?page=end
    last_page_strings='end'
     
     
     
class WatchlistLimitOffset(LimitOffsetPagination):
    
    default_limit=5
    
    max_limit=10
    
    #we can change the name in URl
    limit_query_param='limit'
    offset_query_param='off'
    
class WatchlistCursor(CursorPagination):
    page_size=5
    ordering = '-created' #-> created is a field in DB
    
    
    
# limit define quantos itens quero, e offset define de onde começo a pegar — 
# juntos, servem para paginar resultados em Python, bancos de dados ou APIs.


# CursorPagination é uma forma eficiente, segura e moderna de paginação — 
# em vez de números de página, ela usa um cursor criptografado para navegar entre resultados, 
# ideal para APIs grandes e dinâmicas (como feeds, blogs ou redes sociais).