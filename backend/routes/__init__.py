"""
Routes Package Initialization
"""

from .auth import auth_bp
from .customer import customer_bp
from .employee import employee_bp

__all__ = ['auth_bp', 'customer_bp', 'employee_bp']