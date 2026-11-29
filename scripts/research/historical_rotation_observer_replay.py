import hashlib
import numpy as np
from scipy.ndimage import gaussian_filter, maximum_filter

n = 128
steps = np.array(list(range(1, 50, 2)) + list(range(50, 1001, 10)), dtype=np.int64)
indices = {int(t): i for i, t in enumerate(steps)}
old = np.empty((len(steps), n, n), dtype=np.float64)
new = np.empty_like(old)
maxima = np.empty((len(steps), 3), dtype=np.float64)
np.random.seed(23)
amp = np.random.normal(0.0, 0.1, (n, n))
phase = np.random.uniform(0, 2*np.pi, (n, n))
amp[n//2, n//2] += 1.0
psi = amp * np.exp(1j*phase)
noise = np.random.normal(0.0, 1.0, (n, n))
blurred = gaussian_filter(noise, sigma=10)
delta = blurred / np.max(np.abs(blurred)) * 0.05
phi = np.zeros((n, n), dtype=np.complex128)
kappa = np.ones((n, n), dtype=np.float64) * 0.5


def diffuse(field, rate=0.05):
    return rate * (np.roll(field, 1, axis=0) + np.roll(field, -1, axis=0)
                   + np.roll(field, 1, axis=1) + np.roll(field, -1, axis=1)
                   - 4 * field)


for i in range(1000):
    amp = np.abs(psi)
    gx, gy = np.gradient(amp + delta)
    gm = np.sqrt(np.clip(gx**2 + gy**2, 0, 1e4))
    probability = 1 / (1 + np.exp(-5 * (amp + gm - 0.0)))
    linons = (np.random.rand(n, n) < probability).astype(float)
    effect = (0.01 + 0.01 * amp.clip(min=0)) * linons
    lc = effect * np.exp(1j * np.angle(psi))
    fluct = np.random.normal(0.0, 0.005, (n, n)) * np.exp(1j * np.angle(psi))
    inter = 0.04 * np.clip(phi, -10, 10) * psi
    fx, fy = np.gradient(np.abs(phi))
    psi += -0.004 * (fx + 1j * fy)
    psi += lc + fluct + inter
    psi -= 0.00462 * psi
    psi += diffuse(psi)
    phi += kappa * 0.00070 * (np.clip(np.abs(psi)**2, 0, 1e4) - phi)
    phi += kappa * 0.30 * diffuse(phi)
    amp = np.abs(psi)
    phase = np.angle(psi)
    if i+1 in indices:
        j = indices[i+1]
        x, y = np.gradient(phase)
        old[j] = (np.gradient(y, axis=1) - np.gradient(x, axis=0)) * kappa
        dx = 0.5 * np.angle(np.exp(1j * (np.roll(phase, -1, axis=1) - np.roll(phase, 1, axis=1))))
        dy = 0.5 * np.angle(np.exp(1j * (np.roll(phase, -1, axis=0) - np.roll(phase, 1, axis=0))))
        new[j] = (0.5 * (np.roll(dy, -1, axis=1) - np.roll(dy, 1, axis=1))
                  - 0.5 * (np.roll(dx, -1, axis=0) - np.roll(dx, 1, axis=0))) * kappa
        maxima[j] = (i+1, amp.max(), np.abs(phi).max())
    particles = (amp > 0.12) & (amp == maximum_filter(amp, size=3))
    for cy, cx in np.argwhere(particles):
        phi[max(cy-1, 0):min(cy+2, n), max(cx-1, 0):min(cx+2, n)] += 0.2

expected = {
    'steps': '746fe3acf26d52e4ff309aaa2b8daf9e2294cd8754396a7b817733963df192fc',
    'old': '91cd3da41c8eb75c7e8305a67da0d152abb3a958300aabc0e1e1feecf307b878',
    'new': '7ccb5c0febfc8c67e5d37f8468a8c5dde680bd518d41d8c1423cb45abcfeb38f',
    'maxima': '0bc4758a0c0ed0eec64a59ac9061418208d0b1325cf19e1e395a739cb4714db8',
}
arrays = {'steps': steps, 'old': old, 'new': new, 'maxima': maxima}
for name, array in arrays.items():
    digest = hashlib.sha256(array.astype(array.dtype.newbyteorder('<'), copy=False).tobytes(order='C')).hexdigest()
    print(name, array.shape, digest, flush=True)
    assert digest == expected[name], name
print('PASS: all four archived arrays reproduced byte-for-byte', flush=True)
