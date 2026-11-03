import os
from collections.abc import Iterable
from pathlib import Path
from typing import Literal, Self, final, override

type ExportType = Literal[
    'emfeps',
    'pdf',
    'png',
    'ps',
    'svg',
    'wmf',
    'xaml',
]

type Target = Literal[
    'left',
    'hcenter',
    'right',
    'top',
    'vcenter',
    'bottom',
]

type PNGAntialiasLevel = Literal[0, 1, 2, 3]

type PNGCompressionLevel = Literal[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

type Position = Literal[
    'last',
    'first',
    'biggest',
    'smallest',
    'page',
    'drawing',
    'selection',
    'pref',
]


@final
class Action:
    @override
    def __init__(self, name: str, arg: str | None = None) -> None:
        self.name = name
        self.arg = arg

    @override
    def __str__(self) -> str:
        parts = [self.name]
        if self.arg is not None:
            parts.append(':')
            parts.append(self.arg)
        return ''.join(parts)

    @classmethod
    def about(cls):
        """Inkscape version, authors, licence"""
        return cls('about')

    @classmethod
    def action_list(cls):
        """Print a list of actions and exit"""
        return cls('action-list')

    @classmethod
    def active_window_end(cls):
        """End execution in active window"""
        return cls('active-window-end')

    @classmethod
    def active_window_start(cls):
        """Start execution in active window"""
        return cls('active-window-start')

    @classmethod
    def clone(cls):
        """Create a clone (a copy linked to the original) of selected object"""
        return cls('clone')

    @classmethod
    def clone_link(cls):
        """Relink the selected clones to the object currently on the clipboard"""
        return cls('clone-link')

    @classmethod
    def clone_link_lpe(cls):
        """Creates a new path, applies the Clone original LPE, and refers it to the selected path"""
        return cls('clone-link-lpe')

    @classmethod
    def clone_unlink(cls):
        """Cut the selected clones' links to the originals, turning them into standalone objects"""
        return cls('clone-unlink')

    @classmethod
    def clone_unlink_recursively(cls):
        """Unlink all clones in the selection, even if they are in groups."""
        return cls('clone-unlink-recursively')

    @classmethod
    def convert_dpi_method(cls):
        """Set DPI conversion method for legacy Inkscape files"""
        return cls('convert-dpi-method')

    @classmethod
    def copy(cls):
        """Copy selection to clipboard"""
        return cls('copy')

    @classmethod
    def cut(cls):
        """Cut selection to clipboard"""
        return cls('cut')

    @classmethod
    def debug_info(cls):
        """Print debugging information and exit"""
        return cls('debug-info')

    @classmethod
    def delete(cls):
        """Delete selected items, nodes or text"""
        return cls('delete')

    @classmethod
    def delete_selection(cls):
        """Delete selected items"""
        return cls('delete-selection')

    @classmethod
    def duplicate(cls):
        """Duplicate Selected Objects"""
        return cls('duplicate')

    @classmethod
    def duplicate_transform(cls):
        """Duplicate selected objects and reapply last transformation"""
        return cls('duplicate-transform')

    @classmethod
    def edit_remove_filter(cls):
        """Remove any filters from selected objects"""
        return cls('edit-remove-filter')

    @classmethod
    def element_a_open_link(cls):
        """Open link in web browser"""
        return cls('element-a-open-link')

    @classmethod
    def element_image_crop(cls):
        """Remove parts of the image outside the applied clipping area."""
        return cls('element-image-crop')

    @classmethod
    def element_image_edit(cls):
        """Edit image externally (image must be selected and not embedded)."""
        return cls('element-image-edit')

    @classmethod
    def export_area(cls):
        """Set export area"""
        return cls('export-area')

    @classmethod
    def export_area_drawing(cls):
        """Export drawing area"""
        return cls('export-area-drawing')

    @classmethod
    def export_area_page(cls):
        """Export page area"""
        return cls('export-area-page')

    @classmethod
    def export_area_snap(cls):
        """Snap export area to integer values"""
        return cls('export-area-snap')

    @classmethod
    def export_background(cls):
        """Include background colour in exported file"""
        return cls('export-background')

    @classmethod
    def export_background_opacity(cls):
        """Include background opacity in exported file"""
        return cls('export-background-opacity')

    @classmethod
    def export_do(cls):
        """Do export"""
        return cls('export-do')

    @classmethod
    def export_dpi(cls):
        """Set export DPI"""
        return cls('export-dpi')

    @classmethod
    def export_filename(cls, path: os.PathLike[str] | str):
        """Set export file name"""
        return cls('export-filename', arg=str(Path(path)))

    @classmethod
    def export_height(cls, height: float):
        """Set export height"""
        return cls('export-height', arg=str(height))

    @classmethod
    def export_id(cls, id: Iterable[str] | str, *ids: Iterable[str] | str):
        """Export selected ID(s)"""
        tokens: list[str] = []
        for item in (id, *ids):
            if isinstance(item, str):
                tokens.append(item)
            else:
                tokens.extend(item)
        return cls('export-id', arg=';'.join(tokens))

    @classmethod
    def export_id_only(cls):
        """Hide any objects not given in export-id option"""
        return cls('export-id-only')

    @classmethod
    def export_ignore_filters(cls):
        """Export without filters to avoid rasterisation for PDF, PS, EPS"""
        return cls('export-ignore-filters')

    @classmethod
    def export_latex(cls):
        """Export LaTeX"""
        return cls('export-latex')

    @classmethod
    def export_margin(cls):
        """Set additional export margin"""
        return cls('export-margin')

    @classmethod
    def export_overwrite(cls):
        """Allow to overwrite existing files during export"""
        return cls('export-overwrite')

    @classmethod
    def export_pdf_version(cls):
        """Set PDF version"""
        return cls('export-pdf-version')

    @classmethod
    def export_plain_svg(cls):
        """Export as plain SVG"""
        return cls('export-plain-svg')

    @classmethod
    def export_png_antialias(cls, level: PNGAntialiasLevel):
        """Set antialiasing level for PNG export"""
        return cls('export-png-antialias', arg=str(level))

    @classmethod
    def export_png_color_mode(cls):
        """Set colour mode for PNG export"""
        return cls('export-png-color-mode')

    @classmethod
    def export_png_compression(cls, level: PNGCompressionLevel):
        """Set compression level for PNG export"""
        return cls('export-png-compression', arg=str(level))

    @classmethod
    def export_png_use_dithering(cls):
        """Set dithering for PNG export"""
        return cls('export-png-use-dithering')

    @classmethod
    def export_ps_level(cls):
        """Set PostScript level"""
        return cls('export-ps-level')

    @classmethod
    def export_text_to_path(cls):
        """Convert texts to paths in the exported file"""
        return cls('export-text-to-path')

    @classmethod
    def export_type(cls, type: ExportType):
        """Set export file type"""
        return cls('export-type', arg=type)

    @classmethod
    def export_use_hints(cls):
        """Export using saved hints"""
        return cls('export-use-hints')

    @classmethod
    def export_width(cls, width: float):
        """Set export width"""
        return cls('export-width', arg=str(width))

    @classmethod
    def file_close(cls):
        """Close active document"""
        return cls('file-close')

    @classmethod
    def file_new(cls):
        """Open new document using template"""
        return cls('file-new')

    @classmethod
    def file_open(cls, path: os.PathLike[str] | str):
        """Open file"""
        return cls('file-open', arg=str(Path(path)))

    @classmethod
    def file_open_window(cls):
        """Open file window"""
        return cls('file-open-window')

    @classmethod
    def file_rebase(cls):
        """Replace current document's contents by contents of another file"""
        return cls('file-rebase')

    @classmethod
    def fit_canvas_to_selection(cls):
        """Fit the page to the current selection"""
        return cls('fit-canvas-to-selection')

    @classmethod
    def frame(cls):
        """Frame"""
        return cls('frame')

    @classmethod
    def inkscape_version(cls):
        """Print Inkscape version and exit"""
        return cls('inkscape-version')

    @classmethod
    def last_effect(cls):
        """Repeat the last extension with the same settings"""
        return cls('last-effect')

    @classmethod
    def last_effect_pref(cls):
        """Repeat the last extension with new settings"""
        return cls('last-effect-pref')

    @classmethod
    def list_input_types(cls):
        """Print a list of input file extensions and exit"""
        return cls('list-input-types')

    @classmethod
    def no_convert_baseline(cls):
        """Do not convert text baselines in legacy Inkscape files"""
        return cls('no-convert-baseline')

    @classmethod
    def object_add_corners_lpe(cls):
        """Add Corners Live Path Effect to path"""
        return cls('object-add-corners-lpe')

    @classmethod
    def object_align(
        cls,
        target: Target | None = None,
        position: Position | None = None,
        group: bool | None = None,
        anchor: bool | None = None,
    ):
        """Align selected objects"""
        tokens: list[str] = []
        if target is not None:
            tokens.append(target)
        if position is not None:
            tokens.append(position)
        if group:
            tokens.append('group')
        if anchor:
            tokens.append('anchor')
        return cls('object-align', arg=' '.join(tokens))

    @classmethod
    def object_align_on_canvas(cls):
        """Enable on-canvas alignment handles"""
        return cls('object-align-on-canvas')

    @classmethod
    def object_align_text(cls):
        """Align selected text anchors; usage: [[vertical | horizontal] [last|first|biggest|smallest|page|drawing|selection]?"""
        return cls('object-align-text')

    @classmethod
    def object_distribute(cls):
        """Distribute selected objects; usage: [hgap | left | hcenter | right | vgap | top | vcenter | bottom]"""
        return cls('object-distribute')

    @classmethod
    def object_distribute_text(cls):
        """Distribute text anchors; usage [vertical | horizontal]"""
        return cls('object-distribute-text')

    @classmethod
    def object_flip_horizontal(cls):
        """Flip selected objects horizontally"""
        return cls('object-flip-horizontal')

    @classmethod
    def object_flip_vertical(cls):
        """Flip selected objects vertically"""
        return cls('object-flip-vertical')

    @classmethod
    def object_rearrange(cls):
        """Rearrange selected objects; usage: [graph | exchange | exchangez | rotate | randomize | unclump]"""
        return cls('object-rearrange')

    @classmethod
    def object_release_clip(cls):
        """Remove clipping path from selection"""
        return cls('object-release-clip')

    @classmethod
    def object_release_mask(cls):
        """Remove mask from selection"""
        return cls('object-release-mask')

    @classmethod
    def object_remove_overlaps(cls):
        """Remove overlaps between objects: requires two comma separated numbers (horizontal and vertical gaps)"""
        return cls('object-remove-overlaps')

    @classmethod
    def object_rotate_90_ccw(cls):
        """Rotate selection 90° anticlockwise"""
        return cls('object-rotate-90-ccw')

    @classmethod
    def object_rotate_90_cw(cls):
        """Rotate selection 90° clockwise"""
        return cls('object-rotate-90-cw')

    @classmethod
    def object_set_attribute(cls):
        """Set or update an attribute of selected objects; usage: object-set-attribute:attribute name, attribute value;"""
        return cls('object-set-attribute')

    @classmethod
    def object_set_clip(cls):
        """Apply clipping path to selection (using the topmost object as clipping path)"""
        return cls('object-set-clip')

    @classmethod
    def object_set_clip_group(cls):
        """Create a self-clipping group to which objects (not contributing to the clip-path) can be added"""
        return cls('object-set-clip-group')

    @classmethod
    def object_set_inverse_clip(cls):
        """Apply inverse clipping path to selection (Power Clip LPE)"""
        return cls('object-set-inverse-clip')

    @classmethod
    def object_set_inverse_mask(cls):
        """Apply inverse mask to selection (Power Mask LPE)"""
        return cls('object-set-inverse-mask')

    @classmethod
    def object_set_mask(cls):
        """Apply mask to selection (using the topmost object as mask)"""
        return cls('object-set-mask')

    @classmethod
    def object_set_property(cls):
        """Set or update a property on selected objects; usage: object-set-property:property name, property value;"""
        return cls('object-set-property')

    @classmethod
    def object_stroke_to_path(cls):
        """Convert strokes to paths"""
        return cls('object-stroke-to-path')

    @classmethod
    def object_to_guides(cls):
        """Convert selected objects to a collection of guidelines aligned with their edges"""
        return cls('object-to-guides')

    @classmethod
    def object_to_marker(cls):
        """Convert selection to a line marker"""
        return cls('object-to-marker')

    @classmethod
    def object_to_path(cls):
        """Convert shapes to paths"""
        return cls('object-to-path')

    @classmethod
    def object_to_pattern(cls):
        """Convert selection to a rectangle with tiled pattern fill"""
        return cls('object-to-pattern')

    @classmethod
    def object_trace(cls):
        return cls('object-trace')

    @classmethod
    def object_unlink_clones(cls):
        """Unlink clones and symbols"""
        return cls('object-unlink-clones')

    @classmethod
    def open_page(cls):
        """Select PDF page number to import"""
        return cls('open-page')

    @classmethod
    def page_fit_to_selection(cls):
        """Fit the page to the current selection or the drawing if there is no selection"""
        return cls('page-fit-to-selection')

    @classmethod
    def page_rotate(cls):
        """Rotate page by 90-degree rotation steps"""
        return cls('page-rotate')

    @classmethod
    def paste_height(cls):
        """Scale selection vertically to match the height of the copied object"""
        return cls('paste-height')

    @classmethod
    def paste_height_separately(cls):
        """Scale each selected object vertically to match the height of the copied object"""
        return cls('paste-height-separately')

    @classmethod
    def paste_path_effect(cls):
        """Apply the path effect of the copied object to selection"""
        return cls('paste-path-effect')

    @classmethod
    def paste_size(cls):
        """Scale selection to match the size of the copied object"""
        return cls('paste-size')

    @classmethod
    def paste_size_separately(cls):
        """Scale each selected object to match the size of the copied object"""
        return cls('paste-size-separately')

    @classmethod
    def paste_style(cls):
        """Apply the style of the copied object to selection"""
        return cls('paste-style')

    @classmethod
    def paste_width(cls):
        """Scale selection horizontally to match the width of the copied object"""
        return cls('paste-width')

    @classmethod
    def paste_width_separately(cls):
        """Scale each selected object horizontally to match the width of the copied object"""
        return cls('paste-width-separately')

    @classmethod
    def path_break_apart(cls):
        """Break selected paths into subpaths"""
        return cls('path-break-apart')

    @classmethod
    def path_combine(cls):
        """Combine several paths into one"""
        return cls('path-combine')

    @classmethod
    def path_cut(cls):
        """Cut the bottom path's stroke into pieces, removing fill"""
        return cls('path-cut')

    @classmethod
    def path_difference(cls):
        """Create difference of selected paths (bottom minus top)"""
        return cls('path-difference')

    @classmethod
    def path_division(cls):
        """Cut the bottom path into pieces"""
        return cls('path-division')

    @classmethod
    def path_exclusion(cls):
        """Create exclusive OR of selected paths (those parts that belong to only one path)"""
        return cls('path-exclusion')

    @classmethod
    def path_fill_between_paths(cls):
        """Create a fill object using the selected paths"""
        return cls('path-fill-between-paths')

    @classmethod
    def path_flatten(cls):
        """Flatten one or more overlapping objects into their visible parts"""
        return cls('path-flatten')

    @classmethod
    def path_fracture(cls):
        """Fracture one or more overlapping objects into all possible segments"""
        return cls('path-fracture')

    @classmethod
    def path_intersection(cls):
        """Create intersection of selected paths"""
        return cls('path-intersection')

    @classmethod
    def path_simplify(cls):
        """Simplify selected paths (remove extra nodes)"""
        return cls('path-simplify')

    @classmethod
    def path_split(cls):
        """Split selected paths into non-overlapping sections"""
        return cls('path-split')

    @classmethod
    def path_union(cls):
        """Create union of selected paths"""
        return cls('path-union')

    @classmethod
    def pattern_to_object(cls):
        """Extract objects from a tiled pattern fill"""
        return cls('pattern-to-object')

    @classmethod
    def query_all(cls):
        """Query 'x', 'y', 'width', and 'height'"""
        return cls('query-all')

    @classmethod
    def query_height(cls):
        """Query 'height' value(s) of object(s)"""
        return cls('query-height')

    @classmethod
    def query_width(cls):
        """Query 'width' value(s) of object(s)"""
        return cls('query-width')

    @classmethod
    def query_x(cls):
        """Query 'x' value(s) of selected objects"""
        return cls('query-x')

    @classmethod
    def query_y(cls):
        """Query 'y' value(s) of selected objects"""
        return cls('query-y')

    @classmethod
    def quit(cls):
        """Quit Inkscape, check for data loss"""
        return cls('quit')

    @classmethod
    def quit_immediate(cls):
        """Immediately quit Inkscape, no check for data loss"""
        return cls('quit-immediate')

    @classmethod
    def remove_path_effect(cls):
        """Remove any path effects from selected objects"""
        return cls('remove-path-effect')

    @classmethod
    def select_all(cls):
        """Select all; options: 'all' (every object including groups), 'layers', 'no-layers' (top level objects in layers), 'groups' (all groups including layers), 'no-groups' (all objects other than groups and layers, default)"""
        return cls('select-all')

    @classmethod
    def select_by_class(cls, class_: str) -> Self:
        """Select by class"""
        return cls('select-by-class', arg=class_)

    @classmethod
    def select_by_element(cls):
        """Select by SVG element (e.g. 'rect')"""
        return cls('select-by-element')

    @classmethod
    def select_by_id(cls, id: str):
        """Select by ID"""
        return cls('select-by-id', arg=id)

    @classmethod
    def select_by_selector(cls):
        """Select by CSS selector"""
        return cls('select-by-selector')

    @classmethod
    def select_clear(cls):
        """Clear selection"""
        return cls('select-clear')

    @classmethod
    def select_invert(cls):
        return cls('select-invert')

    @classmethod
    def select_list(cls):
        """Print a list of objects in current selection"""
        return cls('select-list')

    @classmethod
    def select_original(cls):
        """Select the object to which the selected clone is linked"""
        return cls('select-original')

    @classmethod
    def selection_bottom(cls):
        """Lower selection to bottom"""
        return cls('selection-bottom')

    @classmethod
    def selection_empty_backup(cls):
        """Empty stored backup of selection of objects or nodes"""
        return cls('selection-empty-backup')

    @classmethod
    def selection_group(cls):
        """Group selected objects"""
        return cls('selection-group')

    @classmethod
    def selection_hide(cls):
        """Hide all selected objects"""
        return cls('selection-hide')

    @classmethod
    def selection_link(cls):
        """Add an anchor to selected objects"""
        return cls('selection-link')

    @classmethod
    def selection_lock(cls):
        """Lock all selected objects"""
        return cls('selection-lock')

    @classmethod
    def selection_lower(cls):
        """Lower selection one step"""
        return cls('selection-lower')

    @classmethod
    def selection_make_bitmap_copy(cls):
        """Export selection to a bitmap and insert it into document"""
        return cls('selection-make-bitmap-copy')

    @classmethod
    def selection_raise(cls):
        """Raise selection one step"""
        return cls('selection-raise')

    @classmethod
    def selection_restore_backup(cls):
        """Restore backup of stored selection of objects or nodes"""
        return cls('selection-restore-backup')

    @classmethod
    def selection_set_backup(cls):
        """Set backup of current selection of objects or nodes"""
        return cls('selection-set-backup')

    @classmethod
    def selection_stack_down(cls):
        """Move the selection down in the stack order"""
        return cls('selection-stack-down')

    @classmethod
    def selection_stack_up(cls):
        """Move the selection up in the stack order"""
        return cls('selection-stack-up')

    @classmethod
    def selection_top(cls):
        """Raise selection to top"""
        return cls('selection-top')

    @classmethod
    def selection_ungroup(cls):
        """Ungroup selected objects"""
        return cls('selection-ungroup')

    @classmethod
    def selection_ungroup_pop(cls):
        """Pop selected objects out of group"""
        return cls('selection-ungroup-pop')

    @classmethod
    def selection_unhide(cls):
        """Unhide all selected objects"""
        return cls('selection-unhide')

    @classmethod
    def selection_unhide_below(cls):
        """Unhide all items inside selected objects"""
        return cls('selection-unhide-below')

    @classmethod
    def selection_unlock(cls):
        """Unlock all selected objects"""
        return cls('selection-unlock')

    @classmethod
    def selection_unlock_below(cls):
        """Unlock all items inside selected objects"""
        return cls('selection-unlock-below')

    @classmethod
    def swap_fill_and_stroke(cls):
        """Swap fill and stroke of an object"""
        return cls('swap-fill-and-stroke')

    @classmethod
    def system_data_directory(cls):
        """Print system data directory and exit"""
        return cls('system-data-directory')

    @classmethod
    def text_convert_to_glyphs(cls):
        """Convert text into individual glyphs"""
        return cls('text-convert-to-glyphs')

    @classmethod
    def text_convert_to_regular(cls):
        """Convert flowed text to regular text object (preserves appearance)"""
        return cls('text-convert-to-regular')

    @classmethod
    def text_flow_into_frame(cls):
        """Put text into a frame (path or shape), creating a flowed text linked to the frame object"""
        return cls('text-flow-into-frame')

    @classmethod
    def text_flow_subtract_frame(cls):
        """Flow text around a frame (path or shape), only available for SVG 2.0 Flow text."""
        return cls('text-flow-subtract-frame')

    @classmethod
    def text_put_on_path(cls):
        """Put text on path"""
        return cls('text-put-on-path')

    @classmethod
    def text_remove_from_path(cls):
        """Remove text from path"""
        return cls('text-remove-from-path')

    @classmethod
    def text_unflow(cls):
        """Remove text from frame (creates a single-line text object)"""
        return cls('text-unflow')

    @classmethod
    def text_unkern(cls):
        """Remove all manual kerns and glyph rotations from a text object"""
        return cls('text-unkern')

    @classmethod
    def transform_grow(cls):
        """Grow/shrink selected objects"""
        return cls('transform-grow')

    @classmethod
    def transform_grow_step(cls):
        """Grow/shrink selected objects by multiple of step value"""
        return cls('transform-grow-step')

    @classmethod
    def transform_reapply(cls):
        """Reapply the last transformation to the selection"""
        return cls('transform-reapply')

    @classmethod
    def transform_remove(cls):
        """Remove any transforms from selected objects"""
        return cls('transform-remove')

    @classmethod
    def transform_rotate(cls):
        """Rotate selected objects by degrees"""
        return cls('transform-rotate')

    @classmethod
    def transform_rotate_step(cls):
        """Rotate selected objects by multiple of step value"""
        return cls('transform-rotate-step')

    @classmethod
    def transform_scale(cls):
        """Scale selected objects by scale factor"""
        return cls('transform-scale')

    @classmethod
    def transform_translate(cls):
        """Translate selected objects (dx,dy)"""
        return cls('transform-translate')

    @classmethod
    def tutorial_advanced(cls):
        """Advanced Inkscape topics"""
        return cls('tutorial-advanced')

    @classmethod
    def tutorial_basic(cls):
        """Getting started with Inkscape"""
        return cls('tutorial-basic')

    @classmethod
    def tutorial_calligraphy(cls):
        """Using the Calligraphy pen tool"""
        return cls('tutorial-calligraphy')

    @classmethod
    def tutorial_design(cls):
        """Principles of design in the tutorial form"""
        return cls('tutorial-design')

    @classmethod
    def tutorial_interpolate(cls):
        """Using the interpolate extension"""
        return cls('tutorial-interpolate')

    @classmethod
    def tutorial_shapes(cls):
        """Using shape tools to create and edit shapes"""
        return cls('tutorial-shapes')

    @classmethod
    def tutorial_tips(cls):
        """Miscellaneous tips and tricks"""
        return cls('tutorial-tips')

    @classmethod
    def tutorial_tracing(cls):
        """Using bitmap tracing"""
        return cls('tutorial-tracing')

    @classmethod
    def tutorial_tracing_pixelart(cls):
        """Using Trace Pixel Art dialogue"""
        return cls('tutorial-tracing-pixelart')

    @classmethod
    def unhide_all(cls):
        """Unhide all objects"""
        return cls('unhide-all')

    @classmethod
    def unlock_all(cls):
        """Unlock all objects"""
        return cls('unlock-all')

    @classmethod
    def unselect(cls):
        """Deselect by ID (deprecated)"""
        return cls('unselect')

    @classmethod
    def unselect_by_id(cls):
        """Deselect by ID"""
        return cls('unselect-by-id')

    @classmethod
    def user_data_directory(cls):
        """Print user data directory and exit"""
        return cls('user-data-directory')

    @classmethod
    def window_close(cls):
        """Close the active window, does not check for data loss"""
        return cls('window-close')

    @classmethod
    def window_crash(cls):
        """Force Inkscape to crash, useful for testing."""
        return cls('window-crash')

    @classmethod
    def window_open(cls):
        """Open a window for the active document; GUI only"""
        return cls('window-open')

    @classmethod
    def window_query_geometry(cls):
        """Query the active window's location and size"""
        return cls('window-query-geometry')

    @classmethod
    def window_set_geometry(cls):
        """Set the active window's location and size (x, y, width, height)"""
        return cls('window-set-geometry')


@final
class Actions:
    @override
    def __init__(self) -> None:
        self.actions: list[Action] = []

    @override
    def __str__(self) -> str:
        return ';'.join(map(str, self.actions))

    def append(self, action: Action) -> None:
        self.actions.append(action)

    def about(self) -> Self:
        """Inkscape version, authors, licence"""
        self.append(Action.about())
        return self

    def action_list(self) -> Self:
        """Print a list of actions and exit"""
        self.append(Action.action_list())
        return self

    def active_window_end(self) -> Self:
        """End execution in active window"""
        self.append(Action.active_window_end())
        return self

    def active_window_start(self) -> Self:
        """Start execution in active window"""
        self.append(Action.active_window_start())
        return self

    def clone(self) -> Self:
        """Create a clone (a copy linked to the original) of selected object"""
        self.append(Action.clone())
        return self

    def clone_link(self) -> Self:
        """Relink the selected clones to the object currently on the clipboard"""
        self.append(Action.clone_link())
        return self

    def clone_link_lpe(self) -> Self:
        """Creates a new path, applies the Clone original LPE, and refers it to the selected path"""
        self.append(Action.clone_link_lpe())
        return self

    def clone_unlink(self) -> Self:
        """Cut the selected clones' links to the originals, turning them into standalone objects"""
        self.append(Action.clone_unlink())
        return self

    def clone_unlink_recursively(self) -> Self:
        """Unlink all clones in the selection, even if they are in groups."""
        self.append(Action.clone_unlink_recursively())
        return self

    def convert_dpi_method(self) -> Self:
        """Set DPI conversion method for legacy Inkscape files"""
        self.append(Action.convert_dpi_method())
        return self

    def copy(self) -> Self:
        """Copy selection to clipboard"""
        self.append(Action.copy())
        return self

    def cut(self) -> Self:
        """Cut selection to clipboard"""
        self.append(Action.cut())
        return self

    def debug_info(self) -> Self:
        """Print debugging information and exit"""
        self.append(Action.debug_info())
        return self

    def delete(self) -> Self:
        """Delete selected items, nodes or text"""
        self.append(Action.delete())
        return self

    def delete_selection(self) -> Self:
        """Delete selected items"""
        self.append(Action.delete_selection())
        return self

    def duplicate(self) -> Self:
        """Duplicate Selected Objects"""
        self.append(Action.duplicate())
        return self

    def duplicate_transform(self) -> Self:
        """Duplicate selected objects and reapply last transformation"""
        self.append(Action.duplicate_transform())
        return self

    def edit_remove_filter(self) -> Self:
        """Remove any filters from selected objects"""
        self.append(Action.edit_remove_filter())
        return self

    def element_a_open_link(self) -> Self:
        """Open link in web browser"""
        self.append(Action.element_a_open_link())
        return self

    def element_image_crop(self) -> Self:
        """Remove parts of the image outside the applied clipping area."""
        self.append(Action.element_image_crop())
        return self

    def element_image_edit(self) -> Self:
        """Edit image externally (image must be selected and not embedded)."""
        self.append(Action.element_image_edit())
        return self

    def export_area(self) -> Self:
        """Set export area"""
        self.append(Action.export_area())
        return self

    def export_area_drawing(self) -> Self:
        """Export drawing area"""
        self.append(Action.export_area_drawing())
        return self

    def export_area_page(self) -> Self:
        """Export page area"""
        self.append(Action.export_area_page())
        return self

    def export_area_snap(self) -> Self:
        """Snap export area to integer values"""
        self.append(Action.export_area_snap())
        return self

    def export_background(self) -> Self:
        """Include background colour in exported file"""
        self.append(Action.export_background())
        return self

    def export_background_opacity(self) -> Self:
        """Include background opacity in exported file"""
        self.append(Action.export_background_opacity())
        return self

    def export_do(self) -> Self:
        """Do export"""
        self.append(Action.export_do())
        return self

    def export_dpi(self) -> Self:
        """Set export DPI"""
        self.append(Action.export_dpi())
        return self

    def export_filename(self, path: os.PathLike[str] | str) -> Self:
        """Set export file name"""
        self.append(Action.export_filename(path))
        return self

    def export_height(self, height: float) -> Self:
        """Set export height"""
        self.append(Action.export_height(height))
        return self

    def export_id(
        self,
        id: Iterable[str] | str,
        *ids: Iterable[str] | str,
    ) -> Self:
        """Export selected ID(s)"""
        self.append(Action.export_id(id, *ids))
        return self

    def export_id_only(self) -> Self:
        """Hide any objects not given in export-id option"""
        self.append(Action.export_id_only())
        return self

    def export_ignore_filters(self) -> Self:
        """Export without filters to avoid rasterisation for PDF, PS, EPS"""
        self.append(Action.export_ignore_filters())
        return self

    def export_latex(self) -> Self:
        """Export LaTeX"""
        self.append(Action.export_latex())
        return self

    def export_margin(self) -> Self:
        """Set additional export margin"""
        self.append(Action.export_margin())
        return self

    def export_overwrite(self) -> Self:
        """Allow to overwrite existing files during export"""
        self.append(Action.export_overwrite())
        return self

    def export_pdf_version(self) -> Self:
        """Set PDF version"""
        self.append(Action.export_pdf_version())
        return self

    def export_plain_svg(self) -> Self:
        """Export as plain SVG"""
        self.append(Action.export_plain_svg())
        return self

    def export_png_antialias(self, level: PNGAntialiasLevel) -> Self:
        """Set antialiasing level for PNG export"""
        self.append(Action.export_png_antialias(level))
        return self

    def export_png_color_mode(self) -> Self:
        """Set colour mode for PNG export"""
        self.append(Action.export_png_color_mode())
        return self

    def export_png_compression(self, level: PNGCompressionLevel) -> Self:
        """Set compression level for PNG export"""
        self.append(Action.export_png_compression(level))
        return self

    def export_png_use_dithering(self) -> Self:
        """Set dithering for PNG export"""
        self.append(Action.export_png_use_dithering())
        return self

    def export_ps_level(self) -> Self:
        """Set PostScript level"""
        self.append(Action.export_ps_level())
        return self

    def export_text_to_path(self) -> Self:
        """Convert texts to paths in the exported file"""
        self.append(Action.export_text_to_path())
        return self

    def export_type(self, type: ExportType) -> Self:
        """Set export file type"""
        self.append(Action.export_type(type))
        return self

    def export_use_hints(self) -> Self:
        """Export using saved hints"""
        self.append(Action.export_use_hints())
        return self

    def export_width(self, width: float) -> Self:
        """Set export width"""
        self.append(Action.export_width(width))
        return self

    def file_close(self) -> Self:
        """Close active document"""
        self.append(Action.file_close())
        return self

    def file_new(self) -> Self:
        """Open new document using template"""
        self.append(Action.file_new())
        return self

    def file_open(self, path: os.PathLike[str] | str) -> Self:
        """Open file"""
        self.append(Action.file_open(path))
        return self

    def file_open_window(self) -> Self:
        """Open file window"""
        self.append(Action.file_open_window())
        return self

    def file_rebase(self) -> Self:
        """Replace current document's contents by contents of another file"""
        self.append(Action.file_rebase())
        return self

    def fit_canvas_to_selection(self) -> Self:
        """Fit the page to the current selection"""
        self.append(Action.fit_canvas_to_selection())
        return self

    def frame(self) -> Self:
        """Frame"""
        self.append(Action.frame())
        return self

    def inkscape_version(self) -> Self:
        """Print Inkscape version and exit"""
        self.append(Action.inkscape_version())
        return self

    def last_effect(self) -> Self:
        """Repeat the last extension with the same settings"""
        self.append(Action.last_effect())
        return self

    def last_effect_pref(self) -> Self:
        """Repeat the last extension with new settings"""
        self.append(Action.last_effect_pref())
        return self

    def list_input_types(self) -> Self:
        """Print a list of input file extensions and exit"""
        self.append(Action.list_input_types())
        return self

    def no_convert_baseline(self) -> Self:
        """Do not convert text baselines in legacy Inkscape files"""
        self.append(Action.no_convert_baseline())
        return self

    def object_add_corners_lpe(self) -> Self:
        """Add Corners Live Path Effect to path"""
        self.append(Action.object_add_corners_lpe())
        return self

    def object_align(
        self,
        target: Target | None = None,
        position: Position | None = None,
        group: bool | None = None,
        anchor: bool | None = None,
    ) -> Self:
        """Align selected objects"""
        self.append(
            Action.object_align(
                target=target,
                position=position,
                group=group,
                anchor=anchor,
            )
        )
        return self

    def object_align_on_canvas(self) -> Self:
        """Enable on-canvas alignment handles"""
        self.append(Action.object_align_on_canvas())
        return self

    def object_align_text(self) -> Self:
        """Align selected text anchors; usage: [[vertical | horizontal] [last|first|biggest|smallest|page|drawing|selection]?"""
        self.append(Action.object_align_text())
        return self

    def object_distribute(self) -> Self:
        """Distribute selected objects; usage: [hgap | left | hcenter | right | vgap | top | vcenter | bottom]"""
        self.append(Action.object_distribute())
        return self

    def object_distribute_text(self) -> Self:
        """Distribute text anchors; usage [vertical | horizontal]"""
        self.append(Action.object_distribute_text())
        return self

    def object_flip_horizontal(self) -> Self:
        """Flip selected objects horizontally"""
        self.append(Action.object_flip_horizontal())
        return self

    def object_flip_vertical(self) -> Self:
        """Flip selected objects vertically"""
        self.append(Action.object_flip_vertical())
        return self

    def object_rearrange(self) -> Self:
        """Rearrange selected objects; usage: [graph | exchange | exchangez | rotate | randomize | unclump]"""
        self.append(Action.object_rearrange())
        return self

    def object_release_clip(self) -> Self:
        """Remove clipping path from selection"""
        self.append(Action.object_release_clip())
        return self

    def object_release_mask(self) -> Self:
        """Remove mask from selection"""
        self.append(Action.object_release_mask())
        return self

    def object_remove_overlaps(self) -> Self:
        """Remove overlaps between objects: requires two comma separated numbers (horizontal and vertical gaps)"""
        self.append(Action.object_remove_overlaps())
        return self

    def object_rotate_90_ccw(self) -> Self:
        """Rotate selection 90° anticlockwise"""
        self.append(Action.object_rotate_90_ccw())
        return self

    def object_rotate_90_cw(self) -> Self:
        """Rotate selection 90° clockwise"""
        self.append(Action.object_rotate_90_cw())
        return self

    def object_set_attribute(self) -> Self:
        """Set or update an attribute of selected objects; usage: object-set-attribute:attribute name, attribute value;"""
        self.append(Action.object_set_attribute())
        return self

    def object_set_clip(self) -> Self:
        """Apply clipping path to selection (using the topmost object as clipping path)"""
        self.append(Action.object_set_clip())
        return self

    def object_set_clip_group(self) -> Self:
        """Create a self-clipping group to which objects (not contributing to the clip-path) can be added"""
        self.append(Action.object_set_clip_group())
        return self

    def object_set_inverse_clip(self) -> Self:
        """Apply inverse clipping path to selection (Power Clip LPE)"""
        self.append(Action.object_set_inverse_clip())
        return self

    def object_set_inverse_mask(self) -> Self:
        """Apply inverse mask to selection (Power Mask LPE)"""
        self.append(Action.object_set_inverse_mask())
        return self

    def object_set_mask(self) -> Self:
        """Apply mask to selection (using the topmost object as mask)"""
        self.append(Action.object_set_mask())
        return self

    def object_set_property(self) -> Self:
        """Set or update a property on selected objects; usage: object-set-property:property name, property value;"""
        self.append(Action.object_set_property())
        return self

    def object_stroke_to_path(self) -> Self:
        """Convert strokes to paths"""
        self.append(Action.object_stroke_to_path())
        return self

    def object_to_guides(self) -> Self:
        """Convert selected objects to a collection of guidelines aligned with their edges"""
        self.append(Action.object_to_guides())
        return self

    def object_to_marker(self) -> Self:
        """Convert selection to a line marker"""
        self.append(Action.object_to_marker())
        return self

    def object_to_path(self) -> Self:
        """Convert shapes to paths"""
        self.append(Action.object_to_path())
        return self

    def object_to_pattern(self) -> Self:
        """Convert selection to a rectangle with tiled pattern fill"""
        self.append(Action.object_to_pattern())
        return self

    def object_trace(self) -> Self:
        self.append(Action.object_trace())
        return self

    def object_unlink_clones(self) -> Self:
        """Unlink clones and symbols"""
        self.append(Action.object_unlink_clones())
        return self

    def open_page(self) -> Self:
        """Select PDF page number to import"""
        self.append(Action.open_page())
        return self

    def page_fit_to_selection(self) -> Self:
        """Fit the page to the current selection or the drawing if there is no selection"""
        self.append(Action.page_fit_to_selection())
        return self

    def page_rotate(self) -> Self:
        """Rotate page by 90-degree rotation steps"""
        self.append(Action.page_rotate())
        return self

    def paste_height(self) -> Self:
        """Scale selection vertically to match the height of the copied object"""
        self.append(Action.paste_height())
        return self

    def paste_height_separately(self) -> Self:
        """Scale each selected object vertically to match the height of the copied object"""
        self.append(Action.paste_height_separately())
        return self

    def paste_path_effect(self) -> Self:
        """Apply the path effect of the copied object to selection"""
        self.append(Action.paste_path_effect())
        return self

    def paste_size(self) -> Self:
        """Scale selection to match the size of the copied object"""
        self.append(Action.paste_size())
        return self

    def paste_size_separately(self) -> Self:
        """Scale each selected object to match the size of the copied object"""
        self.append(Action.paste_size_separately())
        return self

    def paste_style(self) -> Self:
        """Apply the style of the copied object to selection"""
        self.append(Action.paste_style())
        return self

    def paste_width(self) -> Self:
        """Scale selection horizontally to match the width of the copied object"""
        self.append(Action.paste_width())
        return self

    def paste_width_separately(self) -> Self:
        """Scale each selected object horizontally to match the width of the copied object"""
        self.append(Action.paste_width_separately())
        return self

    def path_break_apart(self) -> Self:
        """Break selected paths into subpaths"""
        self.append(Action.path_break_apart())
        return self

    def path_combine(self) -> Self:
        """Combine several paths into one"""
        self.append(Action.path_combine())
        return self

    def path_cut(self) -> Self:
        """Cut the bottom path's stroke into pieces, removing fill"""
        self.append(Action.path_cut())
        return self

    def path_difference(self) -> Self:
        """Create difference of selected paths (bottom minus top)"""
        self.append(Action.path_difference())
        return self

    def path_division(self) -> Self:
        """Cut the bottom path into pieces"""
        self.append(Action.path_division())
        return self

    def path_exclusion(self) -> Self:
        """Create exclusive OR of selected paths (those parts that belong to only one path)"""
        self.append(Action.path_exclusion())
        return self

    def path_fill_between_paths(self) -> Self:
        """Create a fill object using the selected paths"""
        self.append(Action.path_fill_between_paths())
        return self

    def path_flatten(self) -> Self:
        """Flatten one or more overlapping objects into their visible parts"""
        self.append(Action.path_flatten())
        return self

    def path_fracture(self) -> Self:
        """Fracture one or more overlapping objects into all possible segments"""
        self.append(Action.path_fracture())
        return self

    def path_intersection(self) -> Self:
        """Create intersection of selected paths"""
        self.append(Action.path_intersection())
        return self

    def path_simplify(self) -> Self:
        """Simplify selected paths (remove extra nodes)"""
        self.append(Action.path_simplify())
        return self

    def path_split(self) -> Self:
        """Split selected paths into non-overlapping sections"""
        self.append(Action.path_split())
        return self

    def path_union(self) -> Self:
        """Create union of selected paths"""
        self.append(Action.path_union())
        return self

    def pattern_to_object(self) -> Self:
        """Extract objects from a tiled pattern fill"""
        self.append(Action.pattern_to_object())
        return self

    def query_all(self) -> Self:
        """Query 'x', 'y', 'width', and 'height'"""
        self.append(Action.query_all())
        return self

    def query_height(self) -> Self:
        """Query 'height' value(s) of object(s)"""
        self.append(Action.query_height())
        return self

    def query_width(self) -> Self:
        """Query 'width' value(s) of object(s)"""
        self.append(Action.query_width())
        return self

    def query_x(self) -> Self:
        """Query 'x' value(s) of selected objects"""
        self.append(Action.query_x())
        return self

    def query_y(self) -> Self:
        """Query 'y' value(s) of selected objects"""
        self.append(Action.query_y())
        return self

    def quit(self) -> Self:
        """Quit Inkscape, check for data loss"""
        self.append(Action.quit())
        return self

    def quit_immediate(self) -> Self:
        """Immediately quit Inkscape, no check for data loss"""
        self.append(Action.quit_immediate())
        return self

    def remove_path_effect(self) -> Self:
        """Remove any path effects from selected objects"""
        self.append(Action.remove_path_effect())
        return self

    def select_all(self) -> Self:
        """Select all; options: 'all' (every object including groups), 'layers', 'no-layers' (top level objects in layers), 'groups' (all groups including layers), 'no-groups' (all objects other than groups and layers, default)"""
        self.append(Action.select_all())
        return self

    def select_by_class(self, class_: str) -> Self:
        """Select by class"""
        self.append(Action.select_by_class(class_))
        return self

    def select_by_element(self) -> Self:
        """Select by SVG element (e.g. 'rect')"""
        self.append(Action.select_by_element())
        return self

    def select_by_id(self, id: str) -> Self:
        """Select by ID"""
        self.append(Action.select_by_id(id))
        return self

    def select_by_selector(self) -> Self:
        """Select by CSS selector"""
        self.append(Action.select_by_selector())
        return self

    def select_clear(self) -> Self:
        """Clear selection"""
        self.append(Action.select_clear())
        return self

    def select_invert(self) -> Self:
        self.append(Action.select_invert())
        return self

    def select_list(self) -> Self:
        """Print a list of objects in current selection"""
        self.append(Action.select_list())
        return self

    def select_original(self) -> Self:
        """Select the object to which the selected clone is linked"""
        self.append(Action.select_original())
        return self

    def selection_bottom(self) -> Self:
        """Lower selection to bottom"""
        self.append(Action.selection_bottom())
        return self

    def selection_empty_backup(self) -> Self:
        """Empty stored backup of selection of objects or nodes"""
        self.append(Action.selection_empty_backup())
        return self

    def selection_group(self) -> Self:
        """Group selected objects"""
        self.append(Action.selection_group())
        return self

    def selection_hide(self) -> Self:
        """Hide all selected objects"""
        self.append(Action.selection_hide())
        return self

    def selection_link(self) -> Self:
        """Add an anchor to selected objects"""
        self.append(Action.selection_link())
        return self

    def selection_lock(self) -> Self:
        """Lock all selected objects"""
        self.append(Action.selection_lock())
        return self

    def selection_lower(self) -> Self:
        """Lower selection one step"""
        self.append(Action.selection_lower())
        return self

    def selection_make_bitmap_copy(self) -> Self:
        """Export selection to a bitmap and insert it into document"""
        self.append(Action.selection_make_bitmap_copy())
        return self

    def selection_raise(self) -> Self:
        """Raise selection one step"""
        self.append(Action.selection_raise())
        return self

    def selection_restore_backup(self) -> Self:
        """Restore backup of stored selection of objects or nodes"""
        self.append(Action.selection_restore_backup())
        return self

    def selection_set_backup(self) -> Self:
        """Set backup of current selection of objects or nodes"""
        self.append(Action.selection_set_backup())
        return self

    def selection_stack_down(self) -> Self:
        """Move the selection down in the stack order"""
        self.append(Action.selection_stack_down())
        return self

    def selection_stack_up(self) -> Self:
        """Move the selection up in the stack order"""
        self.append(Action.selection_stack_up())
        return self

    def selection_top(self) -> Self:
        """Raise selection to top"""
        self.append(Action.selection_top())
        return self

    def selection_ungroup(self) -> Self:
        """Ungroup selected objects"""
        self.append(Action.selection_ungroup())
        return self

    def selection_ungroup_pop(self) -> Self:
        """Pop selected objects out of group"""
        self.append(Action.selection_ungroup_pop())
        return self

    def selection_unhide(self) -> Self:
        """Unhide all selected objects"""
        self.append(Action.selection_unhide())
        return self

    def selection_unhide_below(self) -> Self:
        """Unhide all items inside selected objects"""
        self.append(Action.selection_unhide_below())
        return self

    def selection_unlock(self) -> Self:
        """Unlock all selected objects"""
        self.append(Action.selection_unlock())
        return self

    def selection_unlock_below(self) -> Self:
        """Unlock all items inside selected objects"""
        self.append(Action.selection_unlock_below())
        return self

    def swap_fill_and_stroke(self) -> Self:
        """Swap fill and stroke of an object"""
        self.append(Action.swap_fill_and_stroke())
        return self

    def system_data_directory(self) -> Self:
        """Print system data directory and exit"""
        self.append(Action.system_data_directory())
        return self

    def text_convert_to_glyphs(self) -> Self:
        """Convert text into individual glyphs"""
        self.append(Action.text_convert_to_glyphs())
        return self

    def text_convert_to_regular(self) -> Self:
        """Convert flowed text to regular text object (preserves appearance)"""
        self.append(Action.text_convert_to_regular())
        return self

    def text_flow_into_frame(self) -> Self:
        """Put text into a frame (path or shape), creating a flowed text linked to the frame object"""
        self.append(Action.text_flow_into_frame())
        return self

    def text_flow_subtract_frame(self) -> Self:
        """Flow text around a frame (path or shape), only available for SVG 2.0 Flow text."""
        self.append(Action.text_flow_subtract_frame())
        return self

    def text_put_on_path(self) -> Self:
        """Put text on path"""
        self.append(Action.text_put_on_path())
        return self

    def text_remove_from_path(self) -> Self:
        """Remove text from path"""
        self.append(Action.text_remove_from_path())
        return self

    def text_unflow(self) -> Self:
        """Remove text from frame (creates a single-line text object)"""
        self.append(Action.text_unflow())
        return self

    def text_unkern(self) -> Self:
        """Remove all manual kerns and glyph rotations from a text object"""
        self.append(Action.text_unkern())
        return self

    def transform_grow(self) -> Self:
        """Grow/shrink selected objects"""
        self.append(Action.transform_grow())
        return self

    def transform_grow_step(self) -> Self:
        """Grow/shrink selected objects by multiple of step value"""
        self.append(Action.transform_grow_step())
        return self

    def transform_reapply(self) -> Self:
        """Reapply the last transformation to the selection"""
        self.append(Action.transform_reapply())
        return self

    def transform_remove(self) -> Self:
        """Remove any transforms from selected objects"""
        self.append(Action.transform_remove())
        return self

    def transform_rotate(self) -> Self:
        """Rotate selected objects by degrees"""
        self.append(Action.transform_rotate())
        return self

    def transform_rotate_step(self) -> Self:
        """Rotate selected objects by multiple of step value"""
        self.append(Action.transform_rotate_step())
        return self

    def transform_scale(self) -> Self:
        """Scale selected objects by scale factor"""
        self.append(Action.transform_scale())
        return self

    def transform_translate(self) -> Self:
        """Translate selected objects (dx,dy)"""
        self.append(Action.transform_translate())
        return self

    def tutorial_advanced(self) -> Self:
        """Advanced Inkscape topics"""
        self.append(Action.tutorial_advanced())
        return self

    def tutorial_basic(self) -> Self:
        """Getting started with Inkscape"""
        self.append(Action.tutorial_basic())
        return self

    def tutorial_calligraphy(self) -> Self:
        """Using the Calligraphy pen tool"""
        self.append(Action.tutorial_calligraphy())
        return self

    def tutorial_design(self) -> Self:
        """Principles of design in the tutorial form"""
        self.append(Action.tutorial_design())
        return self

    def tutorial_interpolate(self) -> Self:
        """Using the interpolate extension"""
        self.append(Action.tutorial_interpolate())
        return self

    def tutorial_shapes(self) -> Self:
        """Using shape tools to create and edit shapes"""
        self.append(Action.tutorial_shapes())
        return self

    def tutorial_tips(self) -> Self:
        """Miscellaneous tips and tricks"""
        self.append(Action.tutorial_tips())
        return self

    def tutorial_tracing(self) -> Self:
        """Using bitmap tracing"""
        self.append(Action.tutorial_tracing())
        return self

    def tutorial_tracing_pixelart(self) -> Self:
        """Using Trace Pixel Art dialogue"""
        self.append(Action.tutorial_tracing_pixelart())
        return self

    def unhide_all(self) -> Self:
        """Unhide all objects"""
        self.append(Action.unhide_all())
        return self

    def unlock_all(self) -> Self:
        """Unlock all objects"""
        self.append(Action.unlock_all())
        return self

    def unselect(self) -> Self:
        """Deselect by ID (deprecated)"""
        self.append(Action.unselect())
        return self

    def unselect_by_id(self) -> Self:
        """Deselect by ID"""
        self.append(Action.unselect_by_id())
        return self

    def user_data_directory(self) -> Self:
        """Print user data directory and exit"""
        self.append(Action.user_data_directory())
        return self

    def window_close(self) -> Self:
        """Close the active window, does not check for data loss"""
        self.append(Action.window_close())
        return self

    def window_crash(self) -> Self:
        """Force Inkscape to crash, useful for testing."""
        self.append(Action.window_crash())
        return self

    def window_open(self) -> Self:
        """Open a window for the active document; GUI only"""
        self.append(Action.window_open())
        return self

    def window_query_geometry(self) -> Self:
        """Query the active window's location and size"""
        self.append(Action.window_query_geometry())
        return self

    def window_set_geometry(self) -> Self:
        """Set the active window's location and size (x, y, width, height)"""
        self.append(Action.window_set_geometry())
        return self
