#version 140

uniform sampler2D texUnit;
uniform sampler2D sharpUnit;  // what is behind the window, before blurring
uniform mat4 colorMatrix;
uniform float offset;
uniform vec2 halfpixel;
uniform vec2 glassSize;       // device pixels; zero for ordinary blur
uniform float glassRadius;
uniform float glassScale;

in vec2 uv;

out vec4 fragColor;

vec4 blurred(vec2 at)
{
    vec4 sum = texture(texUnit, at + vec2(-halfpixel.x * 2.0, 0.0) * offset);
    sum += texture(texUnit, at + vec2(-halfpixel.x, halfpixel.y) * offset) * 2.0;
    sum += texture(texUnit, at + vec2(0.0, halfpixel.y * 2.0) * offset);
    sum += texture(texUnit, at + vec2(halfpixel.x, halfpixel.y) * offset) * 2.0;
    sum += texture(texUnit, at + vec2(halfpixel.x * 2.0, 0.0) * offset);
    sum += texture(texUnit, at + vec2(halfpixel.x, -halfpixel.y) * offset) * 2.0;
    sum += texture(texUnit, at + vec2(0.0, -halfpixel.y * 2.0) * offset);
    sum += texture(texUnit, at + vec2(-halfpixel.x, -halfpixel.y) * offset) * 2.0;
    return sum / 12.0;
}

void main(void)
{
    if (glassSize.x <= 0.0) {
        fragColor = blurred(uv) * colorMatrix;
        return;
    }

    // Distance to the rounded edge of the pane, and the direction pointing out of it.
    vec2 p = (uv - 0.5) * glassSize;
    vec2 q = abs(p) - glassSize * 0.5 + glassRadius;
    float d = length(max(q, 0.0)) + min(max(q.x, q.y), 0.0) - glassRadius;
    vec2 n = (q.x > 0.0 && q.y > 0.0) ? normalize(q) : (q.x > q.y ? vec2(1.0, 0.0) : vec2(0.0, 1.0));
    n *= sign(p + 0.0001);

    // The rim is a lens: the closer to the edge, the further in it looks, a little
    // differently for each colour, and the clearer it gets.
    float t = clamp(1.0 + d / (30.0 * glassScale), 0.0, 1.0);
    float bend = t * t * t * 46.0 * glassScale;
    vec2 shift = -n * bend / glassSize;
    vec4 clear = vec4(texture(sharpUnit, uv + shift * 0.90).r, texture(sharpUnit, uv + shift).g, texture(sharpUnit, uv + shift * 1.10).b, 1.0);
    vec4 soft = blurred(uv + shift);
    fragColor = mix(soft, clear, t * t * 0.5) * colorMatrix;
}
