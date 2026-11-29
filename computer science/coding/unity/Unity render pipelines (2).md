in [[Unity]] a [[Rendering|Render]] pipeline is a way to render the scene into a 2D frame.

### Options:

- **Built-In Render Pipeline** works on all platforms and is pretty reliable. It’s easy to use, but it is built-in to Unity, so it’s not very customizable. It isn’t the most efficient, either.

- **[[Universal Render Pipeline]] (URP)** is ideal for mobile, web, and VR projects, since it is highly optimized for performance. It’s a bit more complex to configure, but it is more customizable than the Built-In Render Pipeline.

- **High Definition Render Pipeline** (**HDRP**) is designed to produce high-quality graphics for high-end platforms, like consoles or gaming computers, where there is plenty of processing power. It is very complex to configure, so should only be used by people with lots of graphics experience.

URP and HDRP are both **Scriptable Render Pipelines** (**SRPs**). SRPs are highly customizable and can even be written from scratch.