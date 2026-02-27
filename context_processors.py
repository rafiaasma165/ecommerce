from accounts.models import Cart, CartItems


def cart_context(request):
    """Add cart count to context for all templates"""
    cart_count = 0
    
    if request.user.is_authenticated:
        try:
            cart_count = CartItems.objects.filter(
                cart__user=request.user,
                cart__is_paid=False
            ).count()
        except Exception:
            cart_count = 0
    
    return {'cart_count': cart_count}
