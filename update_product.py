#!/usr/bin/env python3
import re

# Read the HTML file
with open('c:\\Users\\Dzone\\Downloads\\milaaagan.01\\index (2).html', 'r', encoding='utf8') as f:
    content = f.read()

print(f'File loaded: {len(content)} characters')

# ==========================================
# CONFIGURATION - CHANGE THESE VALUES
# ==========================================

# 1. Replace product image - current src to new src
# Find the product image <img> tag and replace its src
# Example: Change 'src="products/product1.jpg"' to 'src="products/product-new.jpg"'
old_product_image_src = 'src="milan-ghee-kalamadhyama.mp4"'  # Current product image src
new_product_image_src = 'src="new-product.jpg"'  # New product image src

# 2. Product video hover autoplay configuration
# Find the product video <video> tag and add attributes
# The video should have: autoplay, loop, muted, playsinline
# Then add JavaScript for hover behavior

# Current video src (if different from product image)
old_video_src = 'src="milan-ghee-kalamadhyama.mp4"'
new_video_attrs = 'autoplay muted loop playsinline'

# 3. Hover JavaScript configuration
# Add JavaScript that plays video on mouseenter, pauses on mouseleave
hover_js = '''
<script>
document.addEventListener('DOMContentLoaded', function() {
    var video = document.querySelector('video');
    if (video) {
        video.addEventListener('mouseenter', function() {
            if (video.paused) {
                video.muted = true;
                video.play().catch(function() {
                    // Autoplay may be blocked by browser, that's okay
                });
            }
        });
        video.addEventListener('mouseleave', function() {
            video.pause();
        });
    }
});
</script>'''

# ==========================================
# EXECUTION - Do not modify below this line
# ==========================================

# 1. Replace product image src
if old_product_image_src in content:
    content = content.replace(old_product_image_src, new_product_image_src)
    print(f'Replaced product image src: {old_product_image_src} -> {new_product_image_src}')
else:
    print(f'Product image src "{old_product_image_src}" not found')

# 2. Replace video attributes
if old_video_src in content:
    # Add the required attributes to the video tag
    # Look for <video ...> and add autoplay muted loop playsinline
    video_pattern = r'<video([^>]*)>'
    def add_video_attrs(match):
        attrs = match.group(1)
        # Check if already has some attributes
        if 'autoplay' not in attrs:
            attrs = attrs + ' autoplay muted loop playsinline'
        else:
            # Just ensure muted is there
            attrs = attrs.replace('muted', 'muted')
        return '<video' + attrs + '>'
    content = re.sub(video_pattern, add_video_attrs, content, count=1)
    print('Added video attributes: autoplay muted loop playsinline')
else:
    print(f'Video src "{old_video_src}" not found')

# 3. Add hover JavaScript at the end of the file (before </body>)
if hover_js:
    # Find </body> and insert JavaScript before it
    body_end = content.rfind('</body>')
    if body_end != -1:
        # Insert JavaScript before </body>
        content = content[:body_end] + hover_js + '\n</body>'
        print('Added hover JavaScript for video playback')
    else:
        # If no </body> tag found, append at the end
        content = content + '\n' + hover_js
        print('Added hover JavaScript at end of file')

# Save the file
try:
    with open('c:\\Users\\Dzone\\Downloads\\milaaagan.01\\index (2).html', 'w', encoding='utf8') as f:
        f.write(content)
    print('\\nFile saved successfully!')
    print('Changes applied:')
    print('  1. Product image src updated')
    print('  2. Product video has autoplay/muted/loop/playlines attributes')
    print('  3. Hover JavaScript added for video playback')
except Exception as e:
    print(f'\\nError saving file: {e}')
