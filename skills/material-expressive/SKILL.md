---
name: material-expressive
description: |
  Material Design 3 Expressive - motion, animation, shape morphing, and expressive components for emotionally impactful UX.
  Use this when implementing animations, transitions, shape morphing, motion physics, or expressive design patterns.
  Triggers: "motion", "animation", "transition", "shape morph", "expressive", "easing", "duration", "physics-based motion"
---

# Material Design 3 Expressive

Material 3 Expressive (released May 2025) represents a significant evolution in Google's design system, moving beyond functional consistency to embrace emotionally impactful user experiences. It introduces a new philosophy centered on making interfaces feel **alive, personal, and delightful** through:

- **Physics-based motion** with spring animations
- **35 new abstract shapes** with shape morphing capabilities
- **Variable fonts** with dynamic weight/width axes
- **New expressive components** (toolbars, button groups, split buttons, FAB menus)

## Core Concepts

| Concept | Description | Use For |
|---------|-------------|---------|
| `MotionScheme` | Spring-based animation system | Overall motion control |
| `MaterialShapes` | 35 new abstract shapes | Buttons, cards, components |
| `Shape Morphing` | Smooth transitions between shapes | Press/selection states |
| `Spatial Specs` | Animation specs for position/size changes | Component transformations |
| `Effects Specs` | Animation specs for color/opacity changes | Color transitions |

---

## Motion System

### Motion Schemes

Material 3 Expressive provides two preset motion schemes:

1. **Expressive** (Default/Recommended)
   - Uses springs with lower damping
   - Overshoots final values to add bounce
   - Perfect for hero moments and key interactions
   - Feels alive and emotionally engaging

2. **Standard**
   - Minimal bounce (just a small amount)
   - More functional, utilitarian feel
   - Better for productivity apps
   - Still uses physics but less dramatic

```kotlin
// Apply at theme level
MaterialTheme(
    motionScheme = MotionScheme.expressive() // or MotionScheme.standard()
) {
    // All components inherit this motion scheme
}
```

### Motion Tokens

Motion tokens categorize animations into two types with three speeds each:

| Type | Speed | Use For | Token (Expressive) |
|------|-------|---------|-------------------|
| **Spatial** | Fast | Small components (switches, buttons) | `fastSpatialSpec` |
| **Spatial** | Default | Partial screen coverage (bottom sheets) | `defaultSpatialSpec` |
| **Spatial** | Slow | Full screen transitions | `slowSpatialSpec` |
| **Effects** | Fast | Quick color/opacity changes | `fastEffectsSpec` |
| **Effects** | Default | Standard color transitions | `defaultEffectsSpec` |
| **Effects** | Slow | Deliberate color changes | `slowEffectsSpec` |

**Spatial vs Effects:**
- **Spatial**: Used for position, size, orientation, shape changes. Springs overshoot and bounce.
- **Effects**: Used for color, opacity, alpha changes. Springs resolve quickly without overshoot.

### Theme Setup for Material 3 Expressive

```kotlin
// Gradle dependency
implementation("androidx.compose.material3:material3:1.4.0-alpha14") // or later

// Opt-in annotation for experimental APIs
@OptIn(ExperimentalMaterial3ExpressiveApi::class)

// Using MaterialExpressiveTheme
MaterialExpressiveTheme(
    motionScheme = MotionScheme.expressive() // or standard()
) {
    // Your app content
}
```

---

## Physics-Based Motion

### Spring Animations

The physics-based motion system replaces duration + easing with springs controlled by two parameters:

| Parameter | Controls | Low Value | High Value |
|-----------|----------|-----------|------------|
| `stiffness` | Animation speed | Slower (300) | Faster (1400) |
| `dampingRatio` | Bounce amount | More bounce (0.5-0.6) | Less bounce (1.0+) |

### Standard Spring Values

#### Expressive Scheme Springs
```kotlin
// Fast spatial - small components
spring(dampingRatio = 0.6f, stiffness = 1400f)

// Default spatial - medium components  
spring(dampingRatio = 0.5f, stiffness = 700f)

// Slow spatial - large/full screen
spring(dampingRatio = 0.5f, stiffness = 300f)

// Fast effects - quick color changes
spring(dampingRatio = 1.0f, stiffness = 3800f)

// Default effects - standard color
spring(dampingRatio = 1.0f, stiffness = 1600f)

// Slow effects - deliberate color
spring(dampingRatio = 1.0f, stiffness = 700f)
```

#### Standard Scheme Springs
```kotlin
// Fast spatial
spring(dampingRatio = 0.9f, stiffness = 1400f)

// Default spatial
spring(dampingRatio = 0.9f, stiffness = 700f)

// Slow spatial  
spring(dampingRatio = 0.9f, stiffness = 300f)
```

### Using Spring Animations

```kotlin
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.Spring

// Basic spring animation with animate*AsState
val scale by animateFloatAsState(
    targetValue = if (pressed) 1.2f else 1f,
    animationSpec = spring(
        dampingRatio = Spring.DampingRatioHighBouncy,
        stiffness = Spring.StiffnessMedium
    ),
    label = "scale"
)

// Using MotionScheme tokens from theme
val motionScheme = MaterialTheme.motionScheme

val animatedValue by animateFloatAsState(
    targetValue = if (expanded) 1f else 0f,
    animationSpec = motionScheme.defaultSpatialSpec(),
    label = "expand"
)
```

### Custom Motion Schemes

```kotlin
// Create custom motion scheme
val customMotionScheme = object : MotionScheme {
    override fun <T : Any?> defaultSpatialSpec(): FiniteAnimationSpec<T> =
        spring(dampingRatio = 0.7f, stiffness = 1000f)
    
    override fun <T : Any?> defaultEffectsSpec(): FiniteAnimationSpec<T> =
        spring(dampingRatio = 1.0f, stiffness = 2000f)
    
    override fun <T : Any?> fastSpatialSpec(): FiniteAnimationSpec<T> =
        spring(dampingRatio = 0.6f, stiffness = 1800f)
    
    override fun <T : Any?> fastEffectsSpec(): FiniteAnimationSpec<T> =
        spring(dampingRatio = 1.0f, stiffness = 4000f)
    
    override fun <T : Any?> slowSpatialSpec(): FiniteAnimationSpec<T> =
        spring(dampingRatio = 0.5f, stiffness = 400f)
    
    override fun <T : Any?> slowEffectsSpec(): FiniteAnimationSpec<T> =
        spring(dampingRatio = 1.0f, stiffness = 500f)
}

MaterialTheme(
    motionScheme = customMotionScheme
) {
    // Content with custom motion
}
```

---

## Token-Based Motion

### Using Motion Tokens

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun AnimatedComponent() {
    val motionScheme = MaterialTheme.motionScheme
    
    var expanded by remember { mutableStateOf(false) }
    
    // Use spatial spec for position/size animations
    val size by animateDpAsState(
        targetValue = if (expanded) 200.dp else 100.dp,
        animationSpec = motionScheme.defaultSpatialSpec(),
        label = "size"
    )
    
    // Use effects spec for color/opacity animations
    val alpha by animateFloatAsState(
        targetValue = if (expanded) 1f else 0.5f,
        animationSpec = motionScheme.fastEffectsSpec(),
        label = "alpha"
    )
    
    Box(
        modifier = Modifier
            .size(size)
            .alpha(alpha)
            .clickable { expanded = !expanded },
        contentAlignment = Alignment.Center
    ) {
        Text("Animated")
    }
}
```

### Duration for Non-Spring Animations

When you need duration-based animations (for compatibility or specific timing):

```kotlin
// Using tween with Material 3 easing
val value by animateFloatAsState(
    targetValue = if (enabled) 1f else 0f,
    animationSpec = tween(
        durationMillis = 300,
        easing = FastOutSlowInEasing // or LinearOutSlowInEasing, FastOutLinearInEasing
    ),
    label = "value"
)

// Using keyframes for complex animations
val value by animateFloatAsState(
    targetValue = 1f,
    animationSpec = keyframes {
        durationMillis = 1000
        0f at 0
        0.5f at 400
        0.8f at 700
        1f at 1000
    },
    label = "keyframes"
)
```

---

## Shape Library

### MaterialShapes Class

Material 3 Expressive includes 35 predefined shapes accessible via `MaterialShapes`:

| Category | Shapes |
|----------|--------|
| **Basic** | `Circle`, `Square`, `Oval`, `Pill` |
| **Geometric** | `Triangle`, `Diamond`, `Pentagon`, `Hexagon`, `Octagon` |
| **Directional** | `Arrow`, `SemiCircle`, `Arch`, `Fan` |
| **Organic** | `ClamShell`, `Flower`, `Clover4Leaf`, `Clover8Leaf`, `Leaf`, `Cookie4Sided`, `Cookie6Sided`, `Cookie7Sided`, `Cookie9Sided`, `Cookie12Sided` |
| **Decorative** | `Slanted`, `Bun`, `Boom`, `SoftBoom`, `Ghostish`, `Heart` |
| **Burst** | `Burst`, `SoftBurst`, `Sunny`, `VerySunny` |
| **Pixel** | `PixelCircle`, `PixelTriangle` |
| **Puffy** | `Puffy`, `PuffyDiamond`, `Gem` |

### Using MaterialShapes

```kotlin
import androidx.compose.material3.MaterialShapes
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun ShapedButton() {
    // Use predefined shapes
    Button(
        onClick = { },
        shape = MaterialShapes.Circle.toShape()
    ) {
        Text("Circular Button")
    }
    
    // Different shapes for different sizes
    IconButton(
        onClick = { },
        shape = MaterialShapes.Cookie9Sided.toShape()
    ) {
        Icon(Icons.Default.Add, contentDescription = null)
    }
    
    // Pill shape for chips
    AssistChip(
        onClick = { },
        label = { Text("Chip") },
        shape = MaterialShapes.Pill.toShape()
    )
    
    // Star burst for FAB
    FloatingActionButton(
        onClick = { },
        shape = MaterialShapes.Burst.toShape()
    ) {
        Icon(Icons.Default.Star, contentDescription = null)
    }
}
```

### Shape Morphing

Shape morphing enables smooth transitions between different shapes:

```kotlin
import androidx.compose.material3.MaterialShapes
import androidx.compose.graphics.shapes.Morph
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun MorphingButton() {
    var isChecked by remember { mutableStateOf(false) }
    
    // Define start and end shapes
    val startShape = MaterialShapes.Square
    val endShape = MaterialShapes.Circle
    
    // Create morph with progress
    val morph = remember { Morph(startShape, endShape) }
    val progress by animateFloatAsState(
        targetValue = if (isChecked) 1f else 0f,
        animationSpec = spring(dampingRatio = 0.6f, stiffness = 300f),
        label = "morphProgress"
    )
    
    // Apply morphed shape
    Box(
        modifier = Modifier
            .size(100.dp)
            .clip(morph.toShape(progress))
            .background(MaterialTheme.colorScheme.primary)
            .clickable { isChecked = !isChecked },
        contentAlignment = Alignment.Center
    ) {
        Text(if (isChecked) "Checked" else "Unchecked")
    }
}
```

### Advanced Shape Morphing

```kotlin
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun AdvancedMorphingExample() {
    val shapes = listOf(
        MaterialShapes.Square,
        MaterialShapes.Circle,
        MaterialShapes.Diamond,
        MaterialShapes.Heart,
        MaterialShapes.Flower
    )
    
    var currentIndex by remember { mutableIntStateOf(0) }
    val nextIndex = (currentIndex + 1) % shapes.size
    
    val morph = remember(currentIndex) {
        Morph(shapes[currentIndex], shapes[nextIndex])
    }
    
    val progress by animateFloatAsState(
        targetValue = if (currentIndex == nextIndex) 0f else 1f,
        animationSpec = MaterialTheme.motionScheme.defaultSpatialSpec(),
        label = "shapeMorph"
    )
    
    Button(
        onClick = { currentIndex = nextIndex },
        shape = morph.toShape(progress)
    ) {
        Text("Morph to ${shapes[nextIndex].name}")
    }
}
```

### Converting to Compose Shape

```kotlin
import androidx.compose.graphics.shapes.toShape

// Convert MaterialShapes to Compose Shape
val shape: Shape = MaterialShapes.Circle.toShape()

// Or with morph progress
val morphedShape: Shape = morph.toShape(progress = 0.5f)
```

---

## Expressive Components

### Button Groups

Button groups organize related buttons with expressive interactions:

```kotlin
import androidx.compose.material3.ButtonGroup
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun ButtonGroupExample() {
    val options = listOf("Day", "Week", "Month", "Year")
    var selectedIndex by remember { mutableIntStateOf(0) }
    
    // Standard button group - buttons maintain individual shapes
    ButtonGroup {
        options.forEachIndexed { index, option ->
            Button(
                onClick = { selectedIndex = index },
                colors = if (selectedIndex == index) {
                    ButtonDefaults.filledButtonColors()
                } else {
                    ButtonDefaults.outlinedButtonColors()
                }
            ) {
                Text(option)
            }
        }
    }
    
    // Connected button group - buttons connect with morphing shapes
    ButtonGroup(
        variant = ButtonGroupVariant.Connected
    ) {
        options.forEachIndexed { index, option ->
            val isSelected = selectedIndex == index
            
            Button(
                onClick = { selectedIndex = index },
                shape = if (isSelected) {
                    MaterialShapes.Pill.toShape()
                } else {
                    MaterialTheme.shapes.small
                }
            ) {
                Text(option)
            }
        }
    }
}
```

### Split Button

A button with primary action + dropdown for secondary actions:

```kotlin
import androidx.compose.material3.SplitButtonLayout
import androidx.compose.material3.SplitButtonDefaults
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun SplitButtonExample() {
    var expanded by remember { mutableStateOf(false) }
    val items = listOf("Save" to "Save locally", "Save" to "Save to cloud")
    
    SplitButtonLayout(
        leadingButton = {
            Button(
                onClick = { /* Primary action */ }
            ) {
                Icon(Icons.Default.Save, contentDescription = null)
                Spacer(Modifier.width(8.dp))
                Text("Save")
            }
        },
        trailingButton = {
            SplitButtonDefaults.TrailingButton(
                checked = expanded,
                onCheckedChange = { expanded = it }
            ) {
                Icon(
                    if (expanded) Icons.Default.Close else Icons.Default.ArrowDropDown,
                    contentDescription = if (expanded) "Collapse" else "Expand"
                )
            }
        }
    )
    
    // Menu for secondary actions
    DropdownMenu(
        expanded = expanded,
        onDismissRequest = { expanded = false }
    ) {
        items.forEach { item ->
            DropdownMenuItem(
                text = { Text(item.second) },
                onClick = { expanded = false }
            )
        }
    }
}
```

### Floating Action Button Menu

FAB that expands to reveal multiple related actions:

```kotlin
import androidx.compose.material3.FloatingActionButtonMenu
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun FabMenuExample() {
    var menuExpanded by remember { mutableStateOf(false) }
    
    FloatingActionButtonMenu(
        expanded = menuExpanded,
        onExpandedChange = { menuExpanded = it },
        button = {
            FloatingActionButton(
                onClick = { menuExpanded = !menuExpanded }
            ) {
                Icon(
                    if (menuExpanded) Icons.Default.Close else Icons.Default.Add,
                    contentDescription = if (menuExpanded) "Close" else "Add"
                )
            }
        }
    ) {
        // Menu items
        FloatingActionButtonMenuItem(
            onClick = { menuExpanded = false },
            icon = { Icon(Icons.Default.Create, contentDescription = null) },
            text = { Text("Create") }
        )
        FloatingActionButtonMenuItem(
            onClick = { menuExpanded = false },
            icon = { Icon(Icons.Default.Share, contentDescription = null) },
            text = { Text("Share") }
        )
        FloatingActionButtonMenuItem(
            onClick = { menuExpanded = false },
            icon = { Icon(Icons.Default.Delete, contentDescription = null) },
            text = { Text("Delete") }
        )
    }
}
```

### Toolbars

Material 3 Expressive introduces floating and docked toolbars:

```kotlin
import androidx.compose.material3.HorizontalFloatingToolbar
import androidx.compose.material3.VerticalFloatingToolbar
import androidx.compose.material3.FlexibleBottomAppBar
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun ToolbarExamples() {
    // Horizontal floating toolbar
    HorizontalFloatingToolbar(
        modifier = Modifier.padding(16.dp)
    ) {
        IconButton(onClick = { }) {
            Icon(Icons.Default.Menu, contentDescription = "Menu")
        }
        IconButton(onClick = { }) {
            Icon(Icons.Default.Search, contentDescription = "Search")
        }
        IconButton(onClick = { }) {
            Icon(Icons.Default.MoreVert, contentDescription = "More")
        }
    }
    
    // Vertical floating toolbar
    VerticalFloatingToolbar(
        modifier = Modifier.padding(16.dp)
    ) {
        IconButton(onClick = { }) {
            Icon(Icons.Default.Edit, contentDescription = "Edit")
        }
        IconButton(onClick = { }) {
            Icon(Icons.Default.Delete, contentDescription = "Delete")
        }
        IconButton(onClick = { }) {
            Icon(Icons.Default.Share, contentDescription = "Share")
        }
    }
    
    // Flexible bottom app bar (replaces BottomAppBar)
    FlexibleBottomAppBar {
        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.SpaceEvenly
        ) {
            IconButton(onClick = { }) {
                Icon(Icons.Default.Home, contentDescription = "Home")
            }
            IconButton(onClick = { }) {
                Icon(Icons.Default.Search, contentDescription = "Search")
            }
            IconButton(onClick = { }) {
                Icon(Icons.Default.Person, contentDescription = "Profile")
            }
        }
    }
}
```

### Loading Indicator

New expressive loading indicator with shape morphing:

```kotlin
import androidx.compose.material3.LoadingIndicator
import androidx.compose.material3.ContainedLoadingIndicator
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun LoadingExamples() {
    // Simple loading indicator with morphing shapes
    LoadingIndicator(
        modifier = Modifier.size(48.dp)
    )
    
    // Contained loading indicator
    ContainedLoadingIndicator(
        modifier = Modifier.size(48.dp),
        trackColor = MaterialTheme.colorScheme.surfaceVariant,
        indicatorColor = MaterialTheme.colorScheme.primary
    )
}
```

### Progress Indicators (Updated)

```kotlin
import androidx.compose.material3.CircularWavyProgressIndicator
import androidx.compose.material3.LinearWavyProgressIndicator
import androidx.compose.material3.ExperimentalMaterial3ExpressiveApi

@OptIn(ExperimentalMaterial3ExpressiveApi::class)
@Composable
fun ProgressExamples() {
    var progress by remember { mutableFloatStateOf(0.3f) }
    
    // Wavy circular progress
    CircularWavyProgressIndicator(
        progress = { progress },
        modifier = Modifier.size(64.dp)
    )
    
    // Wavy linear progress
    LinearWavyProgressIndicator(
        progress = { progress },
        modifier = Modifier.fillMaxWidth()
    )
    
    // Indeterminate versions
    CircularWavyProgressIndicator(modifier = Modifier.size(64.dp))
    LinearWavyProgressIndicator(modifier = Modifier.fillMaxWidth())
}
```

---

## Typography Emphasis

### Variable Fonts

Material 3 Expressive uses variable fonts for dynamic typography with adjustable axes:

| Axis | Tag | Range | Description |
|------|-----|-------|-------------|
| **Weight** | `wght` | 100-900 | Stroke thickness |
| **Width** | `wdth` | 50-150% | Horizontal expansion |
| **Optical Size** | `opsz` | Variable | Size-specific adjustments |
| **Grade** | `GRAD` | Variable | Subtle weight adjustments |

### Using Roboto Flex

```kotlin
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.material3.Typography

// Define custom typography with variable fonts
val expressiveTypography = Typography(
    displayLarge = TextStyle(
        fontFamily = FontFamily.Default, // Roboto Flex on Android
        fontWeight = FontWeight.Black,
        fontSize = 57.sp,
        lineHeight = 64.sp,
        letterSpacing = (-0.25).sp
    ),
    headlineLarge = TextStyle(
        fontFamily = FontFamily.Default,
        fontWeight = FontWeight.ExtraBold,
        fontSize = 32.sp,
        lineHeight = 40.sp,
        letterSpacing = (-0.5).sp
    ),
    bodyLarge = TextStyle(
        fontFamily = FontFamily.Default,
        fontWeight = FontWeight.Medium,
        fontSize = 16.sp,
        lineHeight = 24.sp
    )
)

// Apply to theme
MaterialTheme(
    typography = expressiveTypography
) {
    // Content
}
```

### Emphasized Typography Styles

Material 3 Expressive introduces emphasized variants of existing text styles:

```kotlin
// Standard vs Emphasized styles
Text(
    text = "Standard Display",
    style = MaterialTheme.typography.displayLarge // Regular weight
)

Text(
    text = "Emphasized Display",
    style = MaterialTheme.typography.displayLarge.copy(
        fontWeight = FontWeight.Black,
        letterSpacing = (-0.5).sp
    )
)

// Dynamic weight based on state
@Composable
fun DynamicWeightText(text: String, isHighlighted: Boolean) {
    val weight by animateIntAsState(
        targetValue = if (isHighlighted) 700 else 400,
        animationSpec = MaterialTheme.motionScheme.fastEffectsSpec(),
        label = "fontWeight"
    )
    
    Text(
        text = text,
        style = MaterialTheme.typography.headlineLarge.copy(
            fontWeight = FontWeight(weight)
        )
    )
}
```

### Variable Font in Motion

```kotlin
@Composable
fun AnimatedTypography() {
    var isPressed by remember { mutableStateOf(false) }
    
    val weight by animateIntAsState(
        targetValue = if (isPressed) 900 else 400,
        animationSpec = spring(
            dampingRatio = 0.6f,
            stiffness = 1000f
        ),
        label = "fontWeight"
    )
    
    val width by animateIntAsState(
        targetValue = if (isPressed) 150 else 100,
        animationSpec = spring(
            dampingRatio = 0.6f,
            stiffness = 800f
        ),
        label = "fontWidth"
    )
    
    Text(
        text = "Expressive Type",
        modifier = Modifier.clickable { isPressed = !isPressed },
        style = MaterialTheme.typography.displayLarge.copy(
            fontWeight = FontWeight(weight),
            fontStretch = FontStretch.Percentage(width)
        )
    )
}
```

---

## Animation Patterns

### AnimatedContent Transitions

```kotlin
import androidx.compose.animation.AnimatedContent
import androidx.compose.animation.togetherWith
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically

@Composable
fun AnimatedContentExample() {
    var state by remember { mutableStateOf(UiState.Loading) }
    
    AnimatedContent(
        targetState = state,
        transitionSpec = {
            // Material 3 style transitions
            fadeIn(
                animationSpec = MaterialTheme.motionScheme.defaultEffectsSpec()
            ) togetherWith fadeOut(
                animationSpec = MaterialTheme.motionScheme.fastEffectsSpec()
            ) using SizeTransform(clip = false)
        },
        label = "content"
    ) { targetState ->
        when (targetState) {
            UiState.Loading -> LoadingScreen()
            UiState.Success -> SuccessScreen()
            UiState.Error -> ErrorScreen()
        }
    }
}

// With directional transitions
AnimatedContent(
    targetState = page,
    transitionSpec = {
        if (targetState > initialState) {
            slideInHorizontally { it } togetherWith slideOutHorizontally { -it }
        } else {
            slideInHorizontally { -it } togetherWith slideOutHorizontally { it }
        }
    },
    label = "page"
) { targetPage ->
    PageContent(targetPage)
}
```

### AnimatedVisibility

```kotlin
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.expandVertically
import androidx.compose.animation.shrinkVertically
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut

@Composable
fun AnimatedVisibilityExample() {
    var visible by remember { mutableStateOf(true) }
    
    AnimatedVisibility(
        visible = visible,
        enter = fadeIn(
            animationSpec = MaterialTheme.motionScheme.defaultEffectsSpec()
        ) + expandVertically(
            animationSpec = MaterialTheme.motionScheme.defaultSpatialSpec()
        ),
        exit = fadeOut(
            animationSpec = MaterialTheme.motionScheme.fastEffectsSpec()
        ) + shrinkVertically(
            animationSpec = MaterialTheme.motionScheme.defaultSpatialSpec()
        )
    ) {
        Card {
            Text("Expandable Content")
        }
    }
}
```

### Crossfade

```kotlin
import androidx.compose.animation.Crossfade

@Composable
fun CrossfadeExample() {
    var currentTab by remember { mutableStateOf(Tab.Home) }
    
    Crossfade(
        targetState = currentTab,
        animationSpec = tween(durationMillis = 300),
        label = "tab"
    ) { tab ->
        when (tab) {
            Tab.Home -> HomeContent()
            Tab.Search -> SearchContent()
            Tab.Profile -> ProfileContent()
        }
    }
}
```

### Animate Content Size

```kotlin
@Composable
fun ExpandableItem() {
    var expanded by remember { mutableStateOf(false) }
    
    Column(
        modifier = Modifier
            .fillMaxWidth()
            .clickable { expanded = !expanded }
            .animateContentSize(
                animationSpec = spring(
                    dampingRatio = Spring.DampingRatioMediumBouncy,
                    stiffness = Spring.StiffnessLow
                )
            )
    ) {
        Text("Header")
        if (expanded) {
            Text("Expanded content that grows with a smooth animation")
        }
    }
}
```

---

## Micro-Interactions

### Button Press Effects

```kotlin
@Composable
fun PressableButton() {
    var isPressed by remember { mutableStateOf(false) }
    
    val scale by animateFloatAsState(
        targetValue = if (isPressed) 0.95f else 1f,
        animationSpec = spring(
            dampingRatio = Spring.DampingRatioHighBouncy,
            stiffness = Spring.StiffnessMedium
        ),
        label = "buttonScale"
    )
    
    Button(
        onClick = { },
        modifier = Modifier
            .scale(scale)
            .pointerInput(Unit) {
                detectTapGestures(
                    onPress = {
                        isPressed = true
                        tryAwaitRelease()
                        isPressed = false
                    }
                )
            }
    ) {
        Text("Press Me")
    }
}
```

### Bounce Effect

```kotlin
@Composable
fun BounceEffect() {
    var bounce by remember { mutableStateOf(false) }
    
    val offsetY by animateFloatAsState(
        targetValue = if (bounce) 0f else -50f,
        animationSpec = spring(
            dampingRatio = Spring.DampingRatioLowBouncy, // 0.5 = more bounce
            stiffness = Spring.StiffnessMedium
        ),
        label = "bounce"
    )
    
    LaunchedEffect(Unit) {
        while (true) {
            delay(2000)
            bounce = !bounce
        }
    }
    
    Box(
        modifier = Modifier
            .offset(y = offsetY.dp)
            .size(50.dp)
            .background(MaterialTheme.colorScheme.primary, CircleShape)
    )
}
```

### Gesture-Driven Animation

```kotlin
@Composable
fun DraggableCard() {
    val offsetX = remember { Animatable(0f) }
    val offsetY = remember { Animatable(0f) }
    
    Box(
        modifier = Modifier
            .offset { IntOffset(offsetX.value.toInt(), offsetY.value.toInt()) }
            .pointerInput(Unit) {
                detectDragGestures(
                    onDrag = { change, dragAmount ->
                        change.consume()
                        coroutineScope.launch {
                            offsetX.snapTo(offsetX.value + dragAmount.x)
                            offsetY.snapTo(offsetY.value + dragAmount.y)
                        }
                    },
                    onDragEnd = {
                        coroutineScope.launch {
                            // Spring back to center
                            offsetX.animateTo(
                                targetValue = 0f,
                                animationSpec = spring(
                                    dampingRatio = Spring.DampingRatioMediumBouncy,
                                    stiffness = Spring.StiffnessLow
                                )
                            )
                            offsetY.animateTo(
                                targetValue = 0f,
                                animationSpec = spring(
                                    dampingRatio = Spring.DampingRatioMediumBouncy,
                                    stiffness = Spring.StiffnessLow
                                )
                            )
                        }
                    }
                )
            }
    ) {
        Card {
            Text("Drag me!")
        }
    }
}
```

---

## Best Practices

### Motion Accessibility

Always respect user's motion preferences:

```kotlin
import androidx.compose.animation.core.snap

@Composable
fun AccessibleAnimation() {
    val motionScheme = MaterialTheme.motionScheme
    val accessibilitySettings = LocalAccessibilitySettings.current
    
    // Check if reduced motion is preferred
    val animationSpec = if (accessibilitySettings.reduceMotion) {
        snap() // No animation
    } else {
        motionScheme.defaultSpatialSpec()
    }
    
    val animatedValue by animateFloatAsState(
        targetValue = if (expanded) 1f else 0f,
        animationSpec = animationSpec,
        label = "accessible"
    )
}
```

### Performance

```kotlin
// Use appropriate AnimationSpec for the use case
// Springs for gestures and interruptions
val gestureAnimation = spring(dampingRatio = 0.6f, stiffness = 1000f)

// Tweens for predictable timing
val timingAnimation = tween(durationMillis = 300)

// Snap for immediate state changes
val noAnimation = snap()

// Avoid animating expensive properties
// GOOD: Animate alpha, translation, scale
val alpha by animateFloatAsState(targetAlpha, label = "alpha")
val scale by animateFloatAsState(targetScale, label = "scale")

// BAD: Animating width/height causes recomposition
// Use GraphicsLayer instead for complex transforms
```

### Guidelines for Choosing Motion

| Scenario | Recommendation |
|----------|---------------|
| **Hero moments** | Expressive motion scheme with overshoot |
| **Utilitarian interactions** | Standard motion scheme |
| **Small components** | Fast spatial springs |
| **Full screen transitions** | Slow spatial springs |
| **Color/opacity changes** | Effects springs (no overshoot) |
| **Gesture-driven** | Springs with appropriate stiffness |
| **Repeated animations** | Standard scheme to avoid fatigue |
| **Playful/Creative apps** | Expressive scheme throughout |

### The 7 Emphasis Tactics

Material 3 Expressive recommends combining tactics for "hero moments":

1. 🔷 Use a Variety of Shapes
2. 🎨 Apply Rich and Nuanced Colors
3. 📝 Guide Attention with Typography
4. 📐 Play with Size and Scale
5. 💫 Add Fluid and Natural Motion
6. 🧩 Leverage Component Flexibility
7. 🎭 Combine Tactics for "Hero Moments"

---

## Resources

| Resource | URL |
|----------|-----|
| Material Design 3 | https://m3.material.io/ |
| M3 Expressive Blog | https://material.io/blog/building-with-m3-expressive |
| Motion System | https://m3.material.io/styles/motion |
| Motion Theming | https://m3.material.io/blog/m3-expressive-motion-theming |
| Compose Material 3 | https://developer.android.com/develop/ui/compose/designsystems/material3 |
| MotionScheme API | https://developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme |
| MaterialShapes API | https://developer.android.com/reference/kotlin/androidx/compose/material3/MaterialShapes |
| Variable Fonts | https://fonts.google.com/knowledge/introducing_type/introducing_variable_fonts |

---

## Migration from Classic Material 3

```kotlin
// Before: Classic Material 3
MaterialTheme(
    colorScheme = colorScheme,
    typography = typography,
    shapes = shapes
) {
    // Content
}

// After: Material 3 Expressive
@OptIn(ExperimentalMaterial3ExpressiveApi::class)
MaterialExpressiveTheme(
    colorScheme = colorScheme,
    typography = typography,
    shapes = shapes,
    motionScheme = MotionScheme.expressive() // New parameter
) {
    // Content with expressive motion
}
```

### Component Migration Guide

| Old Component | New Expressive Component |
|---------------|------------------------|
| `BottomAppBar` | `FlexibleBottomAppBar` |
| `SegmentedButton` | `ButtonGroup` (connected variant) |
| `CircularProgressIndicator` | `LoadingIndicator` or `CircularWavyProgressIndicator` |
| `LinearProgressIndicator` | `LinearWavyProgressIndicator` |
| - | `SplitButtonLayout` (new) |
| - | `FloatingActionButtonMenu` (new) |
| - | `HorizontalFloatingToolbar` (new) |
| - | `VerticalFloatingToolbar` (new) |
