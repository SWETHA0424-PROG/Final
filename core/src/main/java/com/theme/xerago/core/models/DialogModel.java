package com.theme.xerago.core.models;

import org.apache.sling.api.resource.Resource;
import org.apache.sling.models.annotations.DefaultInjectionStrategy;
import org.apache.sling.models.annotations.Model;
import org.apache.sling.models.annotations.injectorspecific.ValueMapValue;

@Model(
    adaptables = Resource.class,
    resourceType = "xeragotheme/components/dialog-shadcn",
    defaultInjectionStrategy = DefaultInjectionStrategy.OPTIONAL
)
public class DialogModel {

    @ValueMapValue private String triggerText;
    @ValueMapValue private String title;
    @ValueMapValue private String description;

    // appearance & behavior
    @ValueMapValue private String size;         // sm, md, lg, xl
    @ValueMapValue private Boolean openOnLoad;
    @ValueMapValue private Boolean dismissible;
    @ValueMapValue private Boolean overlay;

    // icon
    @ValueMapValue private Boolean showIcon;
    @ValueMapValue private String  iconName;

    // actions
    @ValueMapValue private String primaryLabel;
    @ValueMapValue private String primaryHref;
    @ValueMapValue private String secondaryLabel;
    @ValueMapValue private String secondaryHref;

    public String  getTriggerText()  { return (triggerText == null || triggerText.isEmpty()) ? "Open Dialog" : triggerText; }
    public String  getTitle()        { return title; }
    public String  getDescription()  { return description; }

    public String  getSize()         { return (size == null || size.isEmpty()) ? "md" : size; }
    public boolean getOpenOnLoad()   { return openOnLoad != null && openOnLoad; }
    public boolean getDismissible()  { return dismissible == null || dismissible; }
    public boolean getOverlay()      { return overlay == null || overlay; }

    public boolean getShowIcon()     { return showIcon != null && showIcon; }
    public String  getIconName()     { return (iconName == null) ? "" : iconName; }

    public String  getPrimaryLabel()   { return primaryLabel; }
    public String  getPrimaryHref()    { return primaryHref; }
    public String  getSecondaryLabel() { return secondaryLabel; }
    public String  getSecondaryHref()  { return secondaryHref; }
}
