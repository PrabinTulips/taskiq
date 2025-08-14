"""
Geometric Objects Library for Figure Series Learning
==================================================

This module provides reusable geometric objects for creating interactive
figure series questions and visualizations.
"""

import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.patches import Circle, Rectangle, Polygon, Arrow, Wedge
import math
from typing import List, Tuple, Dict, Any
from dataclasses import dataclass
from enum import Enum

class FillType(Enum):
    NONE = "none"
    SOLID = "solid"
    HATCHED = "hatched"
    DOTTED = "dotted"
    STRIPED = "striped"

class RotationDirection(Enum):
    CLOCKWISE = "cw"
    ANTICLOCKWISE = "acw"

@dataclass
class Position:
    x: float
    y: float

@dataclass
class GeometricStyle:
    fill_type: FillType = FillType.NONE
    color: str = "black"
    line_width: float = 2.0
    size: float = 1.0
    rotation: float = 0.0  # in degrees

class BaseGeometricObject:
    """Base class for all geometric objects"""
    
    def __init__(self, position: Position, style: GeometricStyle):
        self.position = position
        self.style = style
        self.interactive = False
        self.selected = False
        
    def rotate(self, angle: float, direction: RotationDirection = RotationDirection.CLOCKWISE):
        """Rotate the object by given angle"""
        multiplier = -1 if direction == RotationDirection.CLOCKWISE else 1
        self.style.rotation += angle * multiplier
        
    def move(self, dx: float, dy: float):
        """Move the object by dx, dy"""
        self.position.x += dx
        self.position.y += dy
        
    def scale(self, factor: float):
        """Scale the object by given factor"""
        self.style.size *= factor
        
    def render(self, ax):
        """Render the object on matplotlib axis - to be implemented by subclasses"""
        raise NotImplementedError

    # Utility for snapping rotation to discrete angles (e.g., 45° multiples)
    def snap_rotation(self, step_degrees: float = 45.0):
        if step_degrees <= 0:
            return
        self.style.rotation = round(self.style.rotation / step_degrees) * step_degrees

class CircleObject(BaseGeometricObject):
    """Circular geometric object"""
    
    def __init__(self, position: Position, style: GeometricStyle, radius: float = 0.5):
        super().__init__(position, style)
        self.radius = radius
        
    def render(self, ax):
        circle = Circle(
            (self.position.x, self.position.y),
            self.radius * self.style.size,
            facecolor=self._get_fill_color(),
            edgecolor=self.style.color,
            linewidth=self.style.line_width,
            hatch=self._get_hatch_pattern()
        )
        ax.add_patch(circle)
        
        # Add selection indicator if selected
        if self.selected:
            selection_circle = Circle(
                (self.position.x, self.position.y),
                self.radius * self.style.size * 1.2,
                facecolor='none',
                edgecolor='red',
                linewidth=3,
                linestyle='--'
            )
            ax.add_patch(selection_circle)
            
    def _get_fill_color(self):
        if self.style.fill_type == FillType.SOLID:
            return self.style.color
        return 'none'
        
    def _get_hatch_pattern(self):
        if self.style.fill_type == FillType.HATCHED:
            return '///'
        elif self.style.fill_type == FillType.DOTTED:
            return '...'
        elif self.style.fill_type == FillType.STRIPED:
            return '|||'
        return None

class TriangleObject(BaseGeometricObject):
    """Triangular geometric object"""
    
    def __init__(self, position: Position, style: GeometricStyle, size: float = 0.5):
        super().__init__(position, style)
        self.triangle_size = size
        
    def render(self, ax):
        # Create triangle vertices
        vertices = self._get_vertices()
        
        triangle = Polygon(
            vertices,
            facecolor=self._get_fill_color(),
            edgecolor=self.style.color,
            linewidth=self.style.line_width,
            hatch=self._get_hatch_pattern()
        )
        ax.add_patch(triangle)
        
        if self.selected:
            selection_triangle = Polygon(
                vertices,
                facecolor='none',
                edgecolor='red',
                linewidth=3,
                linestyle='--'
            )
            ax.add_patch(selection_triangle)
            
    def _get_vertices(self):
        """Calculate triangle vertices based on position, size, and rotation"""
        size = self.triangle_size * self.style.size
        
        # Base triangle pointing up
        vertices = np.array([
            [0, size],           # top
            [-size/2, -size/2],  # bottom left
            [size/2, -size/2]    # bottom right
        ])
        
        # Apply rotation
        if self.style.rotation != 0:
            angle = math.radians(self.style.rotation)
            cos_a, sin_a = math.cos(angle), math.sin(angle)
            rotation_matrix = np.array([[cos_a, -sin_a], [sin_a, cos_a]])
            vertices = np.dot(vertices, rotation_matrix.T)
            
        # Translate to position
        vertices[:, 0] += self.position.x
        vertices[:, 1] += self.position.y
        
        return vertices
        
    def _get_fill_color(self):
        if self.style.fill_type == FillType.SOLID:
            return self.style.color
        return 'none'
        
    def _get_hatch_pattern(self):
        if self.style.fill_type == FillType.HATCHED:
            return '///'
        elif self.style.fill_type == FillType.DOTTED:
            return '...'
        elif self.style.fill_type == FillType.STRIPED:
            return '|||'
        return None

class RectangleObject(BaseGeometricObject):
    """Rectangular geometric object"""
    
    def __init__(self, position: Position, style: GeometricStyle, width: float = 1.0, height: float = 0.6):
        super().__init__(position, style)
        self.width = width
        self.height = height
        
    def render(self, ax):
        # Calculate rotated rectangle
        rect_patch = self._create_rotated_rectangle()
        ax.add_patch(rect_patch)
        
        if self.selected:
            selection_rect = self._create_rotated_rectangle(selection=True)
            ax.add_patch(selection_rect)
            
    def _create_rotated_rectangle(self, selection=False):
        """Create a rotated rectangle patch"""
        width = self.width * self.style.size
        height = self.height * self.style.size
        
        if self.style.rotation == 0:
            rect = Rectangle(
                (self.position.x - width/2, self.position.y - height/2),
                width, height,
                facecolor='none' if selection else self._get_fill_color(),
                edgecolor='red' if selection else self.style.color,
                linewidth=3 if selection else self.style.line_width,
                linestyle='--' if selection else '-',
                hatch=None if selection else self._get_hatch_pattern()
            )
        else:
            # For rotated rectangles, use Polygon
            vertices = self._get_rotated_vertices(width, height)
            rect = Polygon(
                vertices,
                facecolor='none' if selection else self._get_fill_color(),
                edgecolor='red' if selection else self.style.color,
                linewidth=3 if selection else self.style.line_width,
                linestyle='--' if selection else '-',
                hatch=None if selection else self._get_hatch_pattern()
            )
        return rect
        
    def _get_rotated_vertices(self, width, height):
        """Get vertices for rotated rectangle"""
        # Rectangle corners relative to center
        corners = np.array([
            [-width/2, -height/2],
            [width/2, -height/2],
            [width/2, height/2],
            [-width/2, height/2]
        ])
        
        # Apply rotation
        angle = math.radians(self.style.rotation)
        cos_a, sin_a = math.cos(angle), math.sin(angle)
        rotation_matrix = np.array([[cos_a, -sin_a], [sin_a, cos_a]])
        rotated_corners = np.dot(corners, rotation_matrix.T)
        
        # Translate to position
        rotated_corners[:, 0] += self.position.x
        rotated_corners[:, 1] += self.position.y
        
        return rotated_corners
        
    def _get_fill_color(self):
        if self.style.fill_type == FillType.SOLID:
            return self.style.color
        return 'none'
        
    def _get_hatch_pattern(self):
        if self.style.fill_type == FillType.HATCHED:
            return '///'
        elif self.style.fill_type == FillType.DOTTED:
            return '...'
        elif self.style.fill_type == FillType.STRIPED:
            return '|||'
        return None

class DiamondObject(BaseGeometricObject):
    """Diamond (rhombus) – a square rotated 45°"""

    def __init__(self, position: Position, style: GeometricStyle, size: float = 0.8):
        super().__init__(position, style)
        self.size = size

    def render(self, ax):
        half = (self.size * self.style.size) / 2.0
        # Diamond points before rotation
        vertices = np.array([
            [0, half],
            [half, 0],
            [0, -half],
            [-half, 0]
        ])

        if self.style.rotation != 0:
            angle = math.radians(self.style.rotation)
            rot = np.array([[math.cos(angle), -math.sin(angle)], [math.sin(angle), math.cos(angle)]])
            vertices = np.dot(vertices, rot.T)

        vertices[:, 0] += self.position.x
        vertices[:, 1] += self.position.y

        poly = Polygon(
            vertices,
            facecolor=self.style.color if self.style.fill_type == FillType.SOLID else 'none',
            edgecolor=self.style.color,
            linewidth=self.style.line_width,
            hatch='///' if self.style.fill_type == FillType.HATCHED else None
        )
        ax.add_patch(poly)

class StarObject(BaseGeometricObject):
    """Star-shaped geometric object"""
    
    def __init__(self, position: Position, style: GeometricStyle, num_points: int = 5, 
                 outer_radius: float = 0.5, inner_radius: float = 0.25):
        super().__init__(position, style)
        self.num_points = num_points
        self.outer_radius = outer_radius
        self.inner_radius = inner_radius
        
    def render(self, ax):
        vertices = self._get_star_vertices()
        
        star = Polygon(
            vertices,
            facecolor=self._get_fill_color(),
            edgecolor=self.style.color,
            linewidth=self.style.line_width,
            hatch=self._get_hatch_pattern()
        )
        ax.add_patch(star)
        
        if self.selected:
            selection_star = Polygon(
                vertices,
                facecolor='none',
                edgecolor='red',
                linewidth=3,
                linestyle='--'
            )
            ax.add_patch(selection_star)
            
    def _get_star_vertices(self):
        """Calculate star vertices"""
        outer_r = self.outer_radius * self.style.size
        inner_r = self.inner_radius * self.style.size
        
        vertices = []
        for i in range(self.num_points * 2):
            angle = (i * math.pi / self.num_points) + math.radians(self.style.rotation)
            if i % 2 == 0:  # outer point
                x = self.position.x + outer_r * math.cos(angle)
                y = self.position.y + outer_r * math.sin(angle)
            else:  # inner point
                x = self.position.x + inner_r * math.cos(angle)
                y = self.position.y + inner_r * math.sin(angle)
            vertices.append([x, y])
            
        return np.array(vertices)
        
    def _get_fill_color(self):
        if self.style.fill_type == FillType.SOLID:
            return self.style.color
        return 'none'
        
    def _get_hatch_pattern(self):
        if self.style.fill_type == FillType.HATCHED:
            return '///'
        elif self.style.fill_type == FillType.DOTTED:
            return '...'
        elif self.style.fill_type == FillType.STRIPED:
            return '|||'
        return None

class PentagonObject(BaseGeometricObject):
    """Pentagon geometric object"""
    
    def __init__(self, position: Position, style: GeometricStyle, radius: float = 0.5):
        super().__init__(position, style)
        self.radius = radius
        
    def render(self, ax):
        vertices = self._get_pentagon_vertices()
        
        pentagon = Polygon(
            vertices,
            facecolor=self._get_fill_color(),
            edgecolor=self.style.color,
            linewidth=self.style.line_width,
            hatch=self._get_hatch_pattern()
        )
        ax.add_patch(pentagon)
        
        if self.selected:
            selection_pentagon = Polygon(
                vertices,
                facecolor='none',
                edgecolor='red',
                linewidth=3,
                linestyle='--'
            )
            ax.add_patch(selection_pentagon)
            
    def _get_pentagon_vertices(self):
        """Calculate pentagon vertices"""
        radius = self.radius * self.style.size
        vertices = []
        
        for i in range(5):
            angle = (i * 2 * math.pi / 5) + math.radians(self.style.rotation - 90)  # -90 to point up
            x = self.position.x + radius * math.cos(angle)
            y = self.position.y + radius * math.sin(angle)
            vertices.append([x, y])
            
        return np.array(vertices)
        
    def _get_fill_color(self):
        if self.style.fill_type == FillType.SOLID:
            return self.style.color
        return 'none'
        
    def _get_hatch_pattern(self):
        if self.style.fill_type == FillType.HATCHED:
            return '///'
        elif self.style.fill_type == FillType.DOTTED:
            return '...'
        elif self.style.fill_type == FillType.STRIPED:
            return '|||'
        return None

class HexagonObject(BaseGeometricObject):
    """Regular hexagon"""

    def __init__(self, position: Position, style: GeometricStyle, radius: float = 0.5):
        super().__init__(position, style)
        self.radius = radius

    def render(self, ax):
        r = self.radius * self.style.size
        vertices = []
        for i in range(6):
            angle = math.radians(self.style.rotation) + i * (math.pi / 3)
            x = self.position.x + r * math.cos(angle)
            y = self.position.y + r * math.sin(angle)
            vertices.append([x, y])
        poly = Polygon(
            vertices,
            facecolor=self.style.color if self.style.fill_type == FillType.SOLID else 'none',
            edgecolor=self.style.color,
            linewidth=self.style.line_width,
            hatch='///' if self.style.fill_type == FillType.HATCHED else None
        )
        ax.add_patch(poly)

class CurvedLineObject(BaseGeometricObject):
    """Curved line (S-shape) geometric object"""
    
    def __init__(self, position: Position, style: GeometricStyle, 
                 curve_height: float = 1.0, curve_width: float = 0.5):
        super().__init__(position, style)
        self.curve_height = curve_height
        self.curve_width = curve_width
        
    def render(self, ax):
        # Create S-curve using parametric equations
        t = np.linspace(0, 2*np.pi, 100)
        x_curve = self.curve_width * np.sin(t) * self.style.size
        y_curve = (self.curve_height * t / (2*np.pi) - self.curve_height/2) * self.style.size
        
        # Apply rotation
        if self.style.rotation != 0:
            angle = math.radians(self.style.rotation)
            cos_a, sin_a = math.cos(angle), math.sin(angle)
            x_rot = x_curve * cos_a - y_curve * sin_a
            y_rot = x_curve * sin_a + y_curve * cos_a
            x_curve, y_curve = x_rot, y_rot
            
        # Translate to position
        x_curve += self.position.x
        y_curve += self.position.y
        
        ax.plot(x_curve, y_curve, color=self.style.color, 
                linewidth=self.style.line_width, linestyle='-')
                
        if self.selected:
            ax.plot(x_curve, y_curve, color='red', 
                    linewidth=self.style.line_width + 2, linestyle='--', alpha=0.7)

class SemiCircleObject(BaseGeometricObject):
    """Semi-circle (half disk)"""

    def __init__(self, position: Position, style: GeometricStyle, radius: float = 0.5):
        super().__init__(position, style)
        self.radius = radius

    def render(self, ax):
        # Draw as a Wedge spanning 180 degrees, oriented by rotation
        start_angle = 0 + self.style.rotation
        end_angle = 180 + self.style.rotation
        wedge = Wedge((self.position.x, self.position.y), self.radius * self.style.size,
                      start_angle, end_angle,
                      facecolor=self.style.color if self.style.fill_type == FillType.SOLID else 'none',
                      edgecolor=self.style.color, linewidth=self.style.line_width,
                      hatch='///' if self.style.fill_type == FillType.HATCHED else None)
        ax.add_patch(wedge)

class DotObject(BaseGeometricObject):
    """Dot/Point geometric object"""
    
    def __init__(self, position: Position, style: GeometricStyle, radius: float = 0.1):
        super().__init__(position, style)
        self.radius = radius
        
    def render(self, ax):
        dot = Circle(
            (self.position.x, self.position.y),
            self.radius * self.style.size,
            facecolor=self.style.color,
            edgecolor=self.style.color,
            linewidth=self.style.line_width
        )
        ax.add_patch(dot)
        
        if self.selected:
            selection_circle = Circle(
                (self.position.x, self.position.y),
                self.radius * self.style.size * 2,
                facecolor='none',
                edgecolor='red',
                linewidth=3,
                linestyle='--'
            )
            ax.add_patch(selection_circle)

class ArrowObject(BaseGeometricObject):
    """Arrow geometric object"""
    
    def __init__(self, position: Position, style: GeometricStyle, 
                 length: float = 1.0, width: float = 0.3):
        super().__init__(position, style)
        self.length = length
        self.width = width
        
    def render(self, ax):
        # Calculate arrow end position based on rotation
        angle = math.radians(self.style.rotation)
        end_x = self.position.x + self.length * self.style.size * math.cos(angle)
        end_y = self.position.y + self.length * self.style.size * math.sin(angle)
        
        arrow = patches.FancyArrowPatch(
            (self.position.x, self.position.y),
            (end_x, end_y),
            arrowstyle='->',
            color=self.style.color,
            linewidth=self.style.line_width,
            mutation_scale=20 * self.style.size
        )
        ax.add_patch(arrow)
        
        if self.selected:
            selection_arrow = patches.FancyArrowPatch(
                (self.position.x, self.position.y),
                (end_x, end_y),
                arrowstyle='->',
                color='red',
                linewidth=self.style.line_width + 2,
                linestyle='--',
                mutation_scale=25 * self.style.size,
                alpha=0.7
            )
            ax.add_patch(selection_arrow)

class PlusObject(BaseGeometricObject):
    """Plus sign built from two rectangles"""

    def __init__(self, position: Position, style: GeometricStyle, arm: float = 0.8, thickness: float = 0.2):
        super().__init__(position, style)
        self.arm = arm
        self.thickness = thickness

    def render(self, ax):
        w = self.arm * self.style.size
        t = self.thickness * self.style.size
        # Horizontal bar
        h_rect = Rectangle((self.position.x - w/2, self.position.y - t/2), w, t,
                           facecolor=self.style.color if self.style.fill_type == FillType.SOLID else 'none',
                           edgecolor=self.style.color, linewidth=self.style.line_width)
        # Vertical bar
        v_rect = Rectangle((self.position.x - t/2, self.position.y - w/2), t, w,
                           facecolor=self.style.color if self.style.fill_type == FillType.SOLID else 'none',
                           edgecolor=self.style.color, linewidth=self.style.line_width)
        ax.add_patch(h_rect)
        ax.add_patch(v_rect)

class CrossObject(BaseGeometricObject):
    """Cross (X) built by rotating plus by 45°"""

    def __init__(self, position: Position, style: GeometricStyle, arm: float = 0.8, thickness: float = 0.2):
        super().__init__(position, style)
        self.arm = arm
        self.thickness = thickness

    def render(self, ax):
        # Render two thin rectangles rotated by 45° and -45°
        w = self.arm * self.style.size
        t = self.thickness * self.style.size
        for angle in [45 + self.style.rotation, -45 + self.style.rotation]:
            rad = math.radians(angle)
            dx = (w/2) * math.cos(rad)
            dy = (w/2) * math.sin(rad)
            # Four corners of a thin rotated bar centered at position
            corners = np.array([
                [-dx, -dy], [dx, dy]
            ])
            # Build polygon approximating thickness by creating a rectangle around the line
            # Perpendicular vector
            px = -math.sin(rad) * (t/2)
            py = math.cos(rad) * (t/2)
            pts = np.array([
                [self.position.x - dx - px, self.position.y - dy - py],
                [self.position.x + dx - px, self.position.y + dy - py],
                [self.position.x + dx + px, self.position.y + dy + py],
                [self.position.x - dx + px, self.position.y - dy + py]
            ])
            poly = Polygon(pts,
                           facecolor=self.style.color if self.style.fill_type == FillType.SOLID else 'none',
                           edgecolor=self.style.color, linewidth=self.style.line_width)
            ax.add_patch(poly)

# Factory class for creating geometric objects
class GeometricObjectFactory:
    """Factory for creating geometric objects"""
    
    @staticmethod
    def create_circle(x: float, y: float, **kwargs) -> CircleObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return CircleObject(position, style)
        
    @staticmethod
    def create_triangle(x: float, y: float, **kwargs) -> TriangleObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return TriangleObject(position, style)
        
    @staticmethod
    def create_rectangle(x: float, y: float, **kwargs) -> RectangleObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return RectangleObject(position, style)
        
    @staticmethod
    def create_star(x: float, y: float, **kwargs) -> StarObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return StarObject(position, style)
        
    @staticmethod
    def create_pentagon(x: float, y: float, **kwargs) -> PentagonObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return PentagonObject(position, style)
        
    @staticmethod
    def create_hexagon(x: float, y: float, **kwargs) -> HexagonObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return HexagonObject(position, style)
        
    @staticmethod
    def create_curved_line(x: float, y: float, **kwargs) -> CurvedLineObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return CurvedLineObject(position, style)
        
    @staticmethod
    def create_dot(x: float, y: float, **kwargs) -> DotObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return DotObject(position, style)
        
    @staticmethod
    def create_arrow(x: float, y: float, **kwargs) -> ArrowObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return ArrowObject(position, style)

    @staticmethod
    def create_diamond(x: float, y: float, **kwargs) -> DiamondObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return DiamondObject(position, style)

    @staticmethod
    def create_semicircle(x: float, y: float, **kwargs) -> SemiCircleObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return SemiCircleObject(position, style)

    @staticmethod
    def create_plus(x: float, y: float, **kwargs) -> PlusObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return PlusObject(position, style)

    @staticmethod
    def create_cross(x: float, y: float, **kwargs) -> CrossObject:
        position = Position(x, y)
        style = GeometricStyle(**kwargs)
        return CrossObject(position, style)
