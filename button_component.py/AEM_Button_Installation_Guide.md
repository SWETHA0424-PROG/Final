# AEM Custom Button Component - Installation Guide

## Overview
This package contains a custom button component with ShadCN-inspired styling for Adobe Experience Manager (AEM).

## Package Contents
- `/apps/custom/components/button/` - Component definition and templates
- `/apps/custom/clientlibs/button/` - CSS and JavaScript assets
- Dialog configuration for authoring
- HTL template for rendering

## Installation Steps ##

----1. Upload Package----
1. Access AEM Package Manager: `http://localhost:4502/crx/packmgr/index.jsp`
2. Click "Upload Package"
3. Select the generated ZIP file
4. Click "Upload"

----2. Install Package----
1. Find the uploaded package in the list
2. Click "Install" button
3. Wait for installation to complete
4. Verify installation was successful

----3. Configure Page Template-----
Add the clientlib to your page template or page policy:
```html
<sly data-sly-use.clientLib="/libs/granite/sightly/templates/clientlib.html">
    <sly data-sly-call="${clientLib.css @ categories='custom.button'}"/>
    <sly data-sly-call="${clientLib.js @ categories='custom.button'}"/>
</sly>
```

----4. Test Component----
1. Open page editor
2. Look for "Custom Button" in "Custom Components" group
3. Drag and drop onto page
4. Configure in dialog
5. Preview the result

## Component Configuration##

#Properties Tab
- **Button Text**: The text displayed on the button (required)
- **Link**: URL or page path for the button link
- **Button Variant**: Default, Primary, Secondary, or Outline
- **Button Size**: Small, Medium, or Large
- **Open in New Tab**: Checkbox to open links in new tab
- **Icon Class**: CSS class for icons
- **ID**: Unique identifier for the button

### Accessibility Tab
- **Aria Label**: Screen reader accessible label
- **Title**: Tooltip text for the button

## Styling
The component includes modern ShadCN-inspired styling with:
- Smooth transitions and hover effects
- Responsive design
- Dark mode support
- High contrast mode compatibility
- Focus indicators for accessibility

## JavaScript Features
- Ripple click effects
- Analytics tracking hooks
- Keyboard navigation support
- Dynamic initialization for SPA compatibility

## Troubleshooting

### Component Not Visible
- Verify package installation completed successfully
- Check that clientlib is included in page template
- Ensure component group permissions are correct

### Styling Issues
- Confirm CSS clientlib is loading
- Check for CSS conflicts with existing styles
- Verify browser compatibility

### JavaScript Not Working
- Ensure jQuery is available on the page
- Check browser console for JavaScript errors
- Verify JS clientlib is included after CSS

## Support
For issues or customizations, check the component code in:
- `/apps/custom/components/button/button.html` - HTL template
- `/apps/custom/clientlibs/button/css/button.css` - Styles
- `/apps/custom/clientlibs/button/js/button.js` - JavaScript

## Version: 1.0.0
## Created: 2025-08-28 18:36:07
