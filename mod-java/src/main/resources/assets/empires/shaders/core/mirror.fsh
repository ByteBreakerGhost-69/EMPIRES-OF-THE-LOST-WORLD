#version 150
uniform sampler2D Sampler0;
uniform vec2 ScreenSize;
out vec4 fragColor;
// The reflection was drawn from the same place as the picture itself, so every pixel of the glass takes the same pixel of it.
void main() { fragColor = vec4(texture(Sampler0, gl_FragCoord.xy / ScreenSize).rgb * vec3(0.93, 0.96, 0.97) + vec3(0.02, 0.025, 0.03), 1.0); }
