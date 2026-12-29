// The eight cup explosions, ported line for line from cup-explosions/fx.js. No Unity types in here, so it can be tested anywhere.
// Same space and units as the browser game: feet, y up, right-handed, table top at 2.5. Boom.Step fills Draws; CupBoom.cs puts them on screen.
// One seed and fixed 1/60 steps, so both phones in a match see exactly the same thing.
using System;
using System.Collections.Generic;

namespace CupBooms
{
    public struct V3
    {
        public double X, Y, Z;
        public V3(double x, double y, double z) { X = x; Y = y; Z = z; }
        public static V3 operator +(V3 a, V3 b) => new V3(a.X + b.X, a.Y + b.Y, a.Z + b.Z);
        public static V3 operator -(V3 a, V3 b) => new V3(a.X - b.X, a.Y - b.Y, a.Z - b.Z);
        public static V3 operator *(V3 a, double k) => new V3(a.X * k, a.Y * k, a.Z * k);
        public double Length => Math.Sqrt(X * X + Y * Y + Z * Z);
        public V3 Unit { get { double l = Length; return l > 0 ? this * (1 / l) : this; } }
    }

    public struct Rot
    {
        public double X, Y, Z, W;
        public static readonly Rot None = new Rot { W = 1 };
        /// Turns by x, then y, then z, each about the piece's own axis (three.js order "XYZ").
        public static Rot Euler(double x, double y, double z)
        {
            double a = Math.Cos(x / 2), b = Math.Cos(y / 2), c = Math.Cos(z / 2), d = Math.Sin(x / 2), e = Math.Sin(y / 2), f = Math.Sin(z / 2);
            return new Rot { X = d * b * c + a * e * f, Y = a * e * c - d * b * f, Z = a * b * f + d * e * c, W = a * b * c - d * e * f };
        }
        /// The shortest turn that takes straight up to d (one unit long).
        public static Rot FromUp(V3 d)
        {
            double w = d.Y + 1, x = d.Z, y = 0, z = -d.X;
            if (w < 2.220446049250313e-16) { w = 0; x = 0; y = -1 * 0; z = 1; }
            double l = Math.Sqrt(x * x + y * y + z * z + w * w);
            return new Rot { X = x / l, Y = y / l, Z = z / l, W = w / l };
        }
    }

    public struct Rgb
    {
        public double R, G, B; // linear light
        public Rgb(double r, double g, double b) { R = r; G = g; B = b; }
        static double Lin(double c) => c < .04045 ? c * .0773993808 : Math.Pow(c * .9478672986 + .0521327014, 2.4);
        public static Rgb Hex(string h) { int v = Convert.ToInt32(h.TrimStart('#'), 16); return new Rgb(Lin((v >> 16) / 255.0), Lin((v >> 8 & 255) / 255.0), Lin((v & 255) / 255.0)); }
    }

    /// One piece to draw: where, how it is turned and how big, and its color.
    public struct Piece { public V3 P, S; public Rot Q; public Rgb C; }

    /// One draw call. Mesh and Look are names from the files; Look says how to paint it.
    public class Draw
    {
        public string Mesh, Look;
        public bool Visible, Shadow, Tinted;
        public int Queue; // 0: solid. Otherwise drawn after everything solid, low numbers first.
        public readonly List<Piece> Pieces = new List<Piece>();
        // Only for shapes that bend: new corners each step, for the mesh of this name.
        public float[] Verts, Normals;
        // Only for some looks
        public double Opacity = 1, Glow, Time, MapX, MapY, TileX = 1, TileY = 1;
        internal Piece One { set { Pieces.Clear(); Pieces.Add(value); } }
        internal static readonly Rgb White = new Rgb(1, 1, 1);
        internal void Put(V3 p, Rot q, V3 s) => One = new Piece { P = p, Q = q, S = s, C = White };
        internal void Put(V3 p, Rot q, double s) => Put(p, q, new V3(s, s, s));
    }

    class Bit
    {
        public V3 P, V, Spin; public V3? Rot; public V3? Sz; public Rgb C = Draw.White;
        public double S = 1, G = 1, Drag, Life = 2, Out = .25, In = .05, Wait, T, Size = .1, Along, Thin = 1, Long = 1, Flutter;
        public double? Bounce = .35; public bool Flat, Held, Gone; public Action<Bit, bool> Hit;
    }

    public class Info { public string Id, Name; public double Length; public bool UsesColors; }

    public class Boom
    {
        public static readonly Info[] All =
        {
            new Info { Id = "cannonball", Name = "Cannonball", Length = 1.9 }, new Info { Id = "game-day", Name = "Game Day", Length = 2.4, UsesColors = true },
            new Info { Id = "watermelon", Name = "Watermelon", Length = 2.3 }, new Info { Id = "roman-candle", Name = "Roman Candle", Length = 2.3 },
            new Info { Id = "dice-storm", Name = "Dice Storm", Length = 2.45 }, new Info { Id = "twister", Name = "Twister", Length = 2.5 },
            new Info { Id = "flamingo", Name = "Flamingo", Length = 2.5 }, new Info { Id = "lights-out", Name = "Lights Out", Length = 2.55 },
            new Info { Id = "shark", Name = "Shark Attack", Length = 2.6 },
        };
        const double T = 2.5, HX = 2, HZ = 4, CH = .62, G = 32, PI = Math.PI, TAU = PI * 2, Tick = 1 / 60.0;

        public readonly List<Draw> Draws = new List<Draw>();
        public readonly Info Kind;
        public double Time { get; private set; }
        public bool Done { get; private set; }
        /// Every number that starts at 0 on purpose reads the same on both phones: take the seed from the match, never from the clock.
        public Boom(string id, V3 cup, bool near, long seed, string color1 = "#c8102e", string color2 = "#ffffff", Action<double, double> hop = null, double mouth = Mouth, double rim = T + CH)
        {
            Kind = Array.Find(All, k => k.Id == id) ?? throw new ArgumentException(id);
            MR = mouth; TOP = rim; this.seed = Math.Max(1, seed % 2147483647); c = cup; z = near ? .72 : 1.12; this.hop = hop ?? ((a, b) => { });
            up = id switch { "cannonball" => Cannonball(), "game-day" => GameDay(color1, color2), "watermelon" => Watermelon(), "roman-candle" => RomanCandle(), "dice-storm" => DiceStorm(), "twister" => Twister(), "flamingo" => Flamingo(), "shark" => Shark(), _ => LightsOut() };
        }
        double owed;
        /// Call once a frame with the frame's own time.
        public void Advance(double dt) { owed += Math.Min(dt, .25); while (owed >= Tick - 1e-9 && !Done) { owed -= Tick; Step(); } }
        /// One fixed step of 1/60 of a second.
        public void Step()
        {
            Time += Tick; if (Time >= Kind.Length + .1) { Done = true; foreach (var d in Draws) d.Visible = false; return; }
            foreach (var b in bags) if (!b.Own) b.Step(Tick);
            up(Time, Tick);
            foreach (var b in bags) if (!b.Own) b.Show();
        }

        // Where it comes out: TOP is the height of the rim and MR the radius of the opening.
        // Nothing may be wider than the opening where it leaves it. Wide: how wide something is h feet above the rim, from the opening up to full.
        public const double Mouth = .23; readonly double TOP, MR;
        double Open(double h) => Ease(0, 1.9 * z, h);
        double Wide(double h, double full) => Mix(MR, full, Open(h));
        readonly V3 c; readonly double z; readonly Action<double, double> hop; readonly Action<double, double> up; readonly List<Bag> bags = new List<Bag>();
        long seed;
        double R() { seed = seed * 16807 % 2147483647; return seed / 2147483647.0; }
        double R(double a) => R() * a;
        double R(double a, double b) => a + R() * (b - a);
        TItem Pick<TItem>(TItem[] a) => a[(int)Math.Floor(R() * a.Length)];
        static double Clamp(double x, double a = 0, double b = 1) => Math.Max(a, Math.Min(b, x));
        static double Ease(double a, double b, double x) { x = Clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }
        static double Mix(double a, double b, double t) => a + (b - a) * t;
        static double Sin(double x) => Math.Sin(x); static double Cos(double x) => Math.Cos(x);
        static V3 Out(double a, double sp, double up) => new V3(Cos(a) * sp, up, Sin(a) * sp);
        static Rgb[] Cols(params string[] h) => Array.ConvertAll(h, Rgb.Hex);
        void Hop(double jump = 1, double level = .6) => hop(jump, level);
        Rot lastQ = Rot.None;

        // A bag of identical pieces that fly, bounce and shrink away.
        class Bag
        {
            public readonly Boom B; public readonly Draw D; public readonly List<Bit> A = new List<Bit>(); readonly int max; public bool Own;
            public Bag(Boom b, string mesh, string look, int max, bool shadow, bool tint, int queue) { B = b; this.max = max; D = new Draw { Mesh = mesh, Look = look, Shadow = shadow, Tinted = tint, Queue = queue }; b.Draws.Add(D); b.bags.Add(this); }
            public void Add(Bit o)
            {
                if (A.Count >= max) return;
                double x = B.R(TAU), y = B.R(TAU), w = B.R(TAU); if (o.Rot == null) o.Rot = new V3(x, y, w); A.Add(o);
            }
            public void Step(double dt)
            {
                for (int i = A.Count - 1; i >= 0; i--)
                {
                    var b = A[i]; if (b.Wait > 0) { b.Wait -= dt; continue; }
                    b.T += dt; if (b.T >= b.Life) { A.RemoveAt(i); continue; }
                    if (b.Held) continue;
                    double k = Math.Exp(-b.Drag * dt); b.V = new V3(b.V.X * k, b.V.Y * k - G * b.G * dt, b.V.Z * k); double y0 = b.P.Y;
                    b.P += b.V * dt; var r = b.Rot.Value + b.Spin * dt; b.Rot = r;
                    if (b.Flutter != 0) { b.P.X += Sin(b.T * b.Flutter + r.Y) * dt * 1.3; b.P.Z += Cos(b.T * b.Flutter * .8) * dt * 1.1; }
                    bool on = Math.Abs(b.P.X) < HX && Math.Abs(b.P.Z) < HZ && y0 >= T - .05; double lo = (on ? T : 0) + b.Size;
                    if (b.Bounce == null || b.P.Y >= lo || b.V.Y >= 0) continue;
                    if (b.Hit != null) { b.Hit(b, on); if (b.Gone) { A.RemoveAt(i); continue; } }
                    b.P.Y = lo;
                    if (Math.Abs(b.V.Y) < 2.2) { b.V = default; b.G = 0; b.Spin = default; b.Flutter = 0; if (b.Flat) b.Rot = new V3(0, r.Y, 0); }
                    else { b.V = new V3(b.V.X * .7, b.V.Y * -b.Bounce.Value, b.V.Z * .7); b.Spin *= -.6; }
                }
            }
            public void Show()
            {
                D.Pieces.Clear();
                foreach (var b in A)
                {
                    if (b.Wait > 0) continue;
                    double k = b.S * Clamp(b.T / b.In, .01) * Clamp((b.Life - b.T) / b.Out, .001); V3 s;
                    if (b.Along != 0) { double L = b.V.Length; if (L > .01) B.lastQ = Rot.FromUp(b.V * (1 / L)); double w = k * b.Thin; s = new V3(w, k * (b.Long + L * b.Along), w); }
                    else { var r = b.Rot.Value; B.lastQ = Rot.Euler(r.X, r.Y, r.Z); s = b.Sz != null ? b.Sz.Value * k : new V3(k, k, k); }
                    D.Pieces.Add(new Piece { P = b.P, Q = B.lastQ, S = s, C = b.C });
                }
                D.Visible = D.Pieces.Count > 0;
            }
        }
        Bag NewBag(string mesh, string look, int max, bool shadow = true, bool tint = false, int queue = 0) => new Bag(this, mesh, look, max, shadow, tint, queue);
        Draw NewDraw(string mesh, string look, bool shadow = true, int queue = 0) { var d = new Draw { Mesh = mesh, Look = look, Shadow = shadow, Queue = queue }; Draws.Add(d); return d; }
        Bag Puffs() => NewBag("puff", "puff", 90, tint: true, queue: 15);
        Bag Drops() => NewBag("drop", "drop", 760, tint: true);
        static readonly Rgb[] Water = Cols("#ffffff", "#c4ecf7", "#93d8ee", "#6fc3e2");

        /* ---------- 1. Cannonball ---------- */
        void Splat(Bag wet, Bit b, bool on)
        {
            b.Gone = true; if (!on) return;
            wet.Add(new Bit { P = new V3(b.P.X, T + .012 + R(.01), b.P.Z), S = R(.12, .3), G = 0, Bounce = null, Life = R(.7, 1.1), Out = .6, In = .07, Rot = new V3(0, R(TAU), 0), Held = true });
        }
        /// A column of water out of the cup: call it with the time, its height, and how far it has risen and dropped (0 to 1). thick: never thinner than the opening it comes from.
        Action<double, double, double, double> Spout(out double thick)
        {
            const int RN = 56, HN = 34; double W = thick = Math.Max(z, MR / .36); var jet = NewDraw("jet", "jet", queue: 20); var A = new double[(RN + 1) * (HN + 1) * 3];
            return (t, H, up, fall) =>
            {
                jet.Visible = H > .15;
                if (jet.Visible)
                {
                    for (int j = 0, k = 0; j <= HN; j++) for (int i = 0; i <= RN; i++, k += 3)
                    {
                        double y = 1 - Math.Pow(j / (double)HN, 1.8), a = i / (double)RN * TAU; a = PI / 2 - a; // the browser's tube starts at +z and runs toward +x
                        double calm = 1 - .75 * Ease(.84, 1, y), h = y * H, lump = 1 + calm * Open(h) * (.2 * Sin(a * 4 + y * 13 - t * 30) + .13 * Sin(a * 7 - y * 21 - t * 23) + .07 * Sin(a * 13 + y * 34 - t * 41));
                        double r = Wide(h, (.36 + .16 * y + .3 * Math.Exp(-((y - .9) * (y - .9)) / .02) * up) * W * (1 - .45 * fall)) * lump * (y > .9 ? Math.Sqrt(Math.Max(0, 1 - (y - .9) / .1 * ((y - .9) / .1))) : 1);
                        A[k] = Cos(a) * r + Sin(y * 4 + t * 5) * .07 * y; A[k + 1] = h - .05 * (1 - y); A[k + 2] = Sin(a) * r;
                    }
                    jet.MapY = -t * 2.6; Tube(jet, A, RN, HN, true); jet.Put(new V3(c.X, TOP, c.Z), Rot.None, 1);
                }
            };
        }
        Action<double, double> Cannonball()
        {
            Bag wet = NewBag("wet", "wet", 70, shadow: false, queue: 10), drop = Drops();
            var column = Spout(out double W); Hop(1, .35);
            Action<Bit, bool> splat = (b, on) => Splat(wet, b, on);
            for (int k = 0; k < 34; k++) { double a = k / 34.0 * TAU + R(.15); drop.Add(new Bit { P = new V3(c.X + Cos(a) * MR * .8, TOP, c.Z + Sin(a) * MR * .8), V = Out(a, R(5, 8.5) * z, R(8, 13) * z), S = R(.04, .085) * z, Size = .05, Along = .12, C = Pick(Water), Life = 1.6, Hit = splat }); }
            for (int k = 0; k < 90; k++) { double a = R(TAU), e = Math.Sqrt(R()); drop.Add(new Bit { P = new V3(c.X + Cos(a) * e * MR * .8, TOP, c.Z + Sin(a) * e * MR * .8), V = Out(a, e * R(1, 5) * z, R(18, 21.5) * z), S = R(.04, .11) * z, Size = .05, Along = .06, C = Water[R() < .5 ? 0 : R() < .5 ? 1 : 2], Life = R(.8, 1.3), Out = .5, In = .16, Hit = splat }); }
            for (int k = 0; k < 150; k++) { double a = R(TAU); drop.Add(new Bit { P = new V3(c.X, TOP + .5, c.Z), V = Out(a, R(1, 8) * z, R(14, 23) * z), Drag = .5, G = .8, S = R(.022, .05) * z, Size = .03, Along = .12, C = Water[R() < .6 ? 0 : 1], Wait = R(.1), Life = R(.8, 1.4), Out = .4, Hit = (b, on) => b.Gone = true }); }
            // foam that rides on the top of the column and boils over its edge
            var foam = new (Bit b, double a, double e, double w)[110];
            for (int k = 0; k < 110; k++) { var b = new Bit { P = new V3(c.X, TOP, c.Z), Held = true, S = R(.07, .16) * z, C = Water[k % 5 < 3 ? 0 : 1], Life = .98, In = .12, Out = .3 }; drop.Add(b); foam[k] = (b, k * 2.4, Math.Sqrt((k + .5) / 110), R(TAU)); }
            int shed = 0; bool thud = false;
            return (t, dt) =>
            {
                double up = Ease(0, .2, t), fall = Ease(.5, 1.02, t), H = 6.3 * z * up * (1 - fall), top = TOP + H;
                column(t, H, up, fall);
                foreach (var f in foam) { double w = Mix(MR * .8, .8 * W, Open(H)) * f.e * (1 - .35 * fall), q = .5 + .5 * Sin(t * 9 + f.w); f.b.P = new V3(c.X + Cos(f.a + t) * w + Sin(4 + t * 5) * .07, Math.Max(TOP, top - (.08 + .6 * f.e * f.e * f.e) * z + .16 * q * z), c.Z + Sin(f.a + t) * w); }
                while (shed < Math.Min(t, .72) * 420) { shed++; double a = R(TAU), e = shed / 420.0, y = Mix(TOP + .3, top, Math.Sqrt(R())), r = Wide(y - TOP, .3 * W); drop.Add(new Bit { P = new V3(c.X + Cos(a) * r, y, c.Z + Sin(a) * r), V = Out(a, R(1.2, 7) * z, R(-1, 8) * (1 - e * .6) * z), S = R(.025, .075) * z, Size = .05, Along = .11, C = Pick(Water), Life = 1.5, Hit = splat }); }
                if (t > .98 && !thud) { thud = true; for (int k = 0; k < 44; k++) { double a = R(TAU); drop.Add(new Bit { P = new V3(c.X, TOP, c.Z), V = Out(a, R(2, 6) * z, R(3, 8) * z), S = R(.03, .07) * z, Size = .05, Along = .11, C = Pick(Water), Life = 1.2, Hit = splat }); } }
            };
        }
        // Corners of a tube (rows from the top down, one extra column where it closes) and the light directions over it.
        static void Tube(Draw d, double[] A, int rn, int hn, bool closedTop)
        {
            int n = A.Length / 3, w = rn + 1; var N = new V3[n]; d.Verts ??= new float[n * 3]; d.Normals ??= new float[n * 3];
            V3 At(int k) => new V3(A[k * 3], A[k * 3 + 1], A[k * 3 + 2]);
            void Face(int a, int b, int e) { V3 p = At(b), u = At(e) - p, v = At(a) - p, f = new V3(u.Y * v.Z - u.Z * v.Y, u.Z * v.X - u.X * v.Z, u.X * v.Y - u.Y * v.X); N[a] += f; N[b] += f; N[e] += f; }
            for (int j = 0; j < hn; j++) for (int i = 0; i < rn; i++) { int a = j * w + i, b = a + w, e = b + 1, f = a + 1; Face(a, b, f); Face(b, e, f); }
            for (int k = 0; k < n; k++) N[k] = N[k].Unit;
            for (int j = 0; j <= hn; j++) { int l = j * w, m = l + rn; N[l] = N[m] = (N[l] + N[m]).Unit; } // the first and last column are the same line
            if (closedTop) for (int k = 0; k <= rn; k++) N[k] = new V3(0, 1, 0);
            for (int k = 0; k < n * 3; k++) d.Verts[k] = (float)A[k];
            for (int k = 0; k < n; k++) { d.Normals[k * 3] = (float)N[k].X; d.Normals[k * 3 + 1] = (float)N[k].Y; d.Normals[k * 3 + 2] = (float)N[k].Z; }
        }

        /* ---------- 2. Game Day ---------- */
        Action<double, double> GameDay(string color1, string color2)
        {
            Rgb[] A = Cols(color1, color2); Rgb W = Rgb.Hex("#fff8ea"); Bag paper = NewBag("paper", "paper", 420, tint: true), rib = NewBag("cube", "cloth", 600, tint: true), puff = Puffs(); rib.Own = true; Hop(1.1);
            Rgb Cs() => R() < .12 ? W : Pick(A);
            foreach (var (w, n) in new[] { (0.0, 190), (.28, 130) }) for (int k = 0; k < n; k++)
            {
                double a = R(TAU), e = Math.Sqrt(R());
                paper.Add(new Bit { P = new V3(c.X, TOP, c.Z), V = Out(a, e * R(6, 12) * z, R(12, 27) * z), Drag = 1.9, G = .3, Sz = new V3(R(.17, .26) * z, R(.24, .38) * z, .13 * z), Spin = new V3(R(-14, 14), R(-9, 9), R(-14, 14)), Size = .02, Flutter = R(5, 9), C = Cs(), Wait = w + R(.05), Life = R(1.7, 2.2), Out = .35, Bounce = 0 });
            }
            for (int k = 0; k < 8; k++) puff.Add(new Bit { P = new V3(c.X, TOP + .1, c.Z), V = Out(R(TAU), R(.5, 2), R(4, 8)), G = 0, Drag = 4, S = R(.2, .4) * z, In = .25, Life = R(.35, .6), Out = .3, Bounce = null });
            // streamers: each is a head that flies, with a curling tail along the path it took
            var heads = new (V3 v, Rgb c, double w, double d, double q)[12];
            for (int k = 0; k < 12; k++) { double a = (k + R(.7)) / 12 * TAU; heads[k] = (Out(a, R(5, 9) * z, R(14, 21) * z), A[k % 2], R(TAU), k % 2 * .28, R(26, 36)); }
            var dots = NewBag("dot", "cloth", 110, tint: true);
            for (int k = 0; k < 100; k++) { double a = R(TAU), e = Math.Sqrt(R()); dots.Add(new Bit { P = new V3(c.X, TOP, c.Z), V = Out(a, e * R(6, 12) * z, R(12, 26) * z), Drag = 1.9, G = .3, S = R(.06, .11) * z, Spin = new V3(R(-14, 14), R(-9, 9), 0), Size = .02, Flutter = R(5, 9), C = Cs(), Wait = k % 2 * .28 + R(.05), Life = R(1.7, 2.2), Out = .35, Bounce = 0 }); }
            return (t, dt) =>
            {
                rib.D.Pieces.Clear();
                foreach (var h in heads) for (int k = 0; k < 46; k++)
                {
                    double q = t - h.d - k * .0135; if (q < .01) continue;
                    V3 At(double x) { const double g = 1.6; double e = (1 - Math.Exp(-g * x)) / g; return new V3(c.X + h.v.X * e + Cos(h.w + x * h.q) * .26 * Math.Min(1, x * 1.4) * z, Math.Max(T + .05, TOP + h.v.Y * e - 6.5 * x * x * .9), c.Z + h.v.Z * e + Sin(h.w + x * h.q) * .26 * Math.Min(1, x * 1.4) * z); }
                    V3 p = At(q), d = At(q + .0135) - p; double L = d.Length, f = Clamp((2.35 - t) / .35); if (L * 30 > 1e-4) lastQ = Rot.FromUp(d * (1 / L));
                    rib.D.Pieces.Add(new Piece { P = p, Q = lastQ, S = new V3(.095 * z * f + .0001, L * 1.25 * f + .0001, .02), C = h.c });
                }
                rib.D.Visible = rib.D.Pieces.Count > 0 && t < 2.35;
            };
        }

        /* ---------- 3. Watermelon ---------- */
        Action<double, double> Watermelon()
        {
            Draw whole = NewDraw("melon", "melon"), vine = NewDraw("vine", "painted");
            Bag chunk = NewBag("wedge", "melon", 12), bit = NewBag("bit", "bit", 420, tint: true), seedB = NewBag("seed", "seed", 60), wet = NewBag("juice", "juice", 50, shadow: false, queue: 10);
            Hop(.8, .6); double big = 1.25 * z; const double POP = .62; bool popped = false;
            return (t, dt) =>
            {
                whole.Visible = vine.Visible = t < POP;
                if (t < POP)
                {
                    double q = Clamp(t / .4), k = q < 1 ? 1 + 2.1 * Math.Pow(q - 1, 3) + 1.1 * Math.Pow(q - 1, 2) : 1, sh = Ease(.36, POP, t), s = Math.Max(.05, big * k * (1 + .12 * sh));
                    var r = Rot.Euler(0, .6 + t * 1.2, Sin(t * 50) * .07 * sh); var S = new V3(s, s * (1.06 + .13 * Sin(t * 34) * (1 - sh) + .02), s);
                    double seat = MR * 1.1 / s; var p = new V3(c.X + Sin(t * 95) * .07 * sh, TOP + S.Y * Math.Sqrt(Math.Max(0, 1 - seat * seat)), c.Z + Cos(t * 83) * .06 * sh); // it sits in the opening
                    whole.Put(p, r, S); vine.Put(p, r, S); return;
                }
                if (popped) return; popped = true; Hop(1.1, .6); double y = TOP + big;
                for (int k = 0; k < 7; k++) { double a = (k + .5) / 7 * TAU + .6; chunk.Add(new Bit { P = new V3(c.X + Cos(a) * .3, y, c.Z + Sin(a) * .3), V = Out(a, R(4, 7) * z, R(9, 15) * z), Rot = new V3(0, -a + PI, 0), Spin = new V3(R(-9, 9), R(-6, 6), R(-9, 9)), S = big * .8, Size = .3 * z, Life = R(1.45, 1.7), Bounce = .4, In = .001 }); }
                var J = Cols("#ff5a4e", "#ff8a7c", "#f8463d");
                for (int k = 0; k < 330; k++)
                {
                    double a = R(TAU), e = R(-.3, 1);
                    bit.Add(new Bit { P = new V3(c.X, y, c.Z), V = Out(a, Math.Sqrt(1 - e * e) * R(5, 13) * z, (e * R(6, 13) + 5) * z), Spin = new V3(R(9), R(9), R(9)), S = R(.025, .095) * z * (R() < .14 ? 1.7 : 1), Size = .05, C = Pick(J), Life = R(1, 1.6), In = .001,
                        Hit = (b, on) => { b.Gone = true; if (on) wet.Add(new Bit { P = new V3(b.P.X, T + .012 + R(.01), b.P.Z), S = R(.08, .22), Held = true, Rot = new V3(0, R(TAU), 0), Life = R(.6, 1), Out = .5 }); } });
                }
                for (int k = 0; k < 50; k++) { double a = R(TAU); seedB.Add(new Bit { P = new V3(c.X, y, c.Z), V = Out(a, R(3, 12) * z, R(3, 15) * z), S = .085 * z, Spin = new V3(R(-12, 12), R(-12, 12), 0), Size = .05, Life = 1.5, Bounce = .5, In = .001 }); }
            };
        }

        /* ---------- 4. Roman Candle ---------- */
        class Shot { public Rgb K; public double T0; public V3 At; public int N; public bool Go, Boom; }
        Action<double, double> RomanCandle()
        {
            // the yard goes to dusk while it fires, so the colors show against the sky
            Draw dark = NewDraw("sheet", "dark", false, 50), spk = NewGlow(63), bulbs = NewGlow(61); var B = Bulbs();
            Bag star = NewBag("star", "bright", 900, shadow: false, tint: true, queue: 62), puff = Puffs(), shell = NewBag("ball", "bright", 8, shadow: false, tint: true, queue: 62); Hop(.5);
            var K = Cols("#ff3b30", "#fff6e0", "#3d8bff", "#ffc21a", "#ff4fa0"); Rgb gray = Rgb.Hex("#cfc8c0"), tip = Rgb.Hex("#fff3cf");
            double[] X = { -1.7, 1.5, -.4, -2.3, 1.9 }, Y = { 5.2, 6.4, 7.4, 6.8, 4.9 }; var shots = new Shot[5]; const double Rise = .42;
            for (int n = 0; n < 5; n++) shots[n] = new Shot { K = K[n], T0 = .02 + n * .2, At = new V3(c.X + X[n] * z * .95, TOP + Y[n] * z * .86, c.Z + R(-1, 1) * z), N = n };
            return (t, dt) =>
            {
                double dusk = Ease(0, .3, t) * (1 - Ease(1.75, 2.3, t)); dark.Visible = dusk > .001; dark.Glow = dusk * .62; dark.Put(default, Rot.None, 1);
                shell.A.Clear();
                foreach (var s in shots)
                {
                    double q = (t - s.T0) / Rise; if (q < 0) continue;
                    if (!s.Go) { s.Go = true; Hop(.7); for (int k = 0; k < 3; k++) puff.Add(new Bit { P = new V3(c.X, TOP + .1, c.Z), V = Out(R(TAU), R(.5, 2), R(3, 6)), G = 0, Drag = 4, S = R(.12, .22) * z, In = .2, Life = R(.4, .7), Out = .4, Bounce = null, C = gray }); }
                    if (q < 1)
                    {
                        double e = 1 - (1 - q) * (1 - q); var p = new V3(Mix(c.X, s.At.X, e), Mix(TOP, s.At.Y, e), Mix(c.Z, s.At.Z, e)); shell.Add(new Bit { P = p, S = .12 * z, C = tip, T = 1, Life = 9, Held = true });
                        for (int k = 0; k < 7; k++) star.Add(new Bit { P = new V3(p.X + R(-.05, .05), p.Y + R(-.05, .05), p.Z + R(-.05, .05)), V = new V3(R(-1.3, 1.3), R(-5, -1), R(-1.3, 1.3)), G = .35, Thin = .5, Along = .22, S = R(.025, .055) * z, C = R() < .5 ? s.K : tip, Life = R(.2, .46), Out = .25, Bounce = null });
                    }
                    else if (!s.Boom)
                    {
                        s.Boom = true; shell.Add(new Bit { P = s.At, S = .55 * z, C = tip, T = 1, Life = 9, Held = true }); // one white flash, then the flower opens
                        for (int k = 0; k < 130; k++) { double y = 1 - 2 * (k + .5) / 130, a = k * 2.39996, r = Math.Sqrt(1 - y * y), v = (k % 4 != 0 ? R(.92, 1.05) : .5) * 13.5 * z; star.Add(new Bit { P = s.At, V = new V3(Cos(a) * r * v, y * v, Sin(a) * r * v), Drag = 3, G = .3, S = (k % 4 != 0 ? .055 : .05) * z, Thin = .42, Long = 2, Along = .95, C = k % 4 != 0 ? s.K : tip, Life = R(.7, 1.1), Out = .55, In = .01, Bounce = null }); }
                        for (int k = 0; k < 34; k++) { double a = R(TAU), e = R(-1, 1), d = R(1.8, 3.7) * z, w = Math.Sqrt(1 - e * e); star.Add(new Bit { P = new V3(s.At.X + Cos(a) * w * d, s.At.Y + e * d - .5, s.At.Z + Sin(a) * w * d), V = new V3(R(-1, 1), R(-2, .5), R(-1, 1)), G = .12, S = R(.04, .085) * z, Rot = new V3(0, 0, R(TAU)), Spin = new V3(0, 0, R(-20, 20)), C = k % 2 != 0 ? tip : s.K, Wait = R(.4, .85), Life = R(.1, .2), In = .03, Out = .08, Bounce = null }); }
                    }
                }
                GlowOn(spk, star, z * .8, .42, null); Dots(bulbs, B, default, 2.6, dusk, j => .5);
            };
        }
        // A soft dot of light on every spark, in its own color or in one color for all. The dots shrink with the splash, so the near cups do not burn out to white.
        void GlowOn(Draw spk, Bag star, double size, double much, Rgb? one)
        {
            spk.Pieces.Clear(); foreach (var b in star.A) { if (b.Wait > 0) continue; double f = Clamp((b.Life - b.T) / .4) * much; var q = one ?? b.C; spk.Pieces.Add(new Piece { P = b.P, Q = Rot.None, S = new V3(size, size, size), C = new Rgb(f * q.R, f * q.G, f * q.B) }); }
            spk.Visible = spk.Pieces.Count > 0;
        }
        Draw NewGlow(int queue) { var d = NewDraw("quad", "glow", false, queue); d.Tinted = true; return d; }
        // The string of lights over the yard.
        static List<V3> Bulbs() { var B = new List<V3>(); for (int k = 1; k < 20; k += 2) { double x = -5 + k * .5; B.Add(new V3(x, 10 + .35 * (x / 5) * (x / 5) - .3, 0)); } return B; }
        static void Dots(Draw d, List<V3> P, V3 at, double size, double k, Func<int, double> g) { d.Pieces.Clear(); d.Visible = k > .02; for (int j = 0; j < P.Count; j++) { double v = Math.Max(0, g(j) * k); d.Pieces.Add(new Piece { P = P[j] + at, Q = Rot.None, S = new V3(size, size, size), C = new Rgb(v, v * .93, v * .78) }); } }

        /* ---------- 5. Dice Storm ---------- */
        Action<double, double> DiceStorm()
        {
            var B = NewBag("die", "dice", 190, tint: true); var W = Cols("#ffffff", "#ffffff", "#ffffff", "#ff5a48");
            for (int k = 0; k < 170; k++)
            {
                double w = k / 170.0 * .95, a = k * 2.4 + R(.5), e = Math.Sqrt(R());
                B.Add(new Bit { P = new V3(c.X, TOP, c.Z), V = Out(a, (1 + e * 5.2) * z, R(14, 21) * z * (1 - w * .12)), Spin = new V3(R(-16, 16), R(-16, 16), R(-16, 16)), S = (k % 23 == 0 ? .62 : R(.24, .36)) * z, Size = .14 * z, Wait = w, Life = 2.45 - w, In = k % 23 == 0 ? .14 : .05, Out = .22, Bounce = .46, C = Pick(W) });
            }
            int n = 0; return (t, dt) => { if (t < .95 && t * 11 > n) { n++; Hop(.55); } };
        }

        /* ---------- 6. Flamingo ---------- */
        Action<double, double> Flamingo()
        {
            var o = NewDraw("flamingo", "vinyl"); var puff = Puffs(); double dir = c.X > 0 ? -1 : 1, big = 1.12 * z, face = dir > 0 ? -.5 : PI + .5; const double GO = 1.42; Hop(1.1); int n = 0; var drop = Drops();
            for (int k = 0; k < 10; k++) drop.Add(new Bit { P = new V3(c.X, TOP, c.Z), V = Out(R(TAU), R(1, 4), R(5, 10)), S = R(.05, .11) * z, Along = .04, C = Pick(Water), Life = 1, Hit = (b, on) => b.Gone = true });
            return (t, dt) =>
            {
                o.Visible = t < 2.5;
                if (t < GO)
                {
                    double k = 0; for (int j = 0; j < 4; j++) { double u0 = Math.Max(0, t - j * .16); k += .25 * (1 - Math.Exp(-u0 * 17) * Cos(u0 * 26)); }
                    double s0 = Math.Max(.02, big * k), w = Sin(t * 11) * Math.Exp(-Math.Max(0, t - .5) * 1.6), sh = Ease(1.15, GO, t);
                    o.Put(new V3(c.X + Sin(t * 80) * .05 * sh, TOP + .5 * s0 + .06 * Sin(t * 6), c.Z), Rot.Euler(.1 * Sin(t * 5), face + .35 * Sin(t * 4.4), .12 * w), new V3(s0 * (1 + .05 * w), s0 * (1 - .07 * w), s0 * (1 + .05 * w))); return;
                }
                // the plug comes out: off it goes, round and round, getting smaller
                double q = t - GO, u = q / 1.05, s = big * Math.Max(.02, Math.Pow(Math.Max(0, 1 - u), .8) * .8 + .2) * (1 - Ease(.85, 1, u)), a = q * 13, rr = Math.Min(1, q * 4) * 1.5 * z * (1 - u * .35);
                var p = new V3(c.X + dir * (q * 1.6) + Sin(a) * rr * dir, TOP + .5 * big + q * 6.4 * z + Sin(a * 1.35) * .7 * z, c.Z - (1 - Cos(a)) * rr * .6);
                o.Put(p, Rot.Euler(a * .6, face - a * dir, a * .9 * dir), new V3(s * 1.15, s * .8 * (1 + .12 * Sin(q * 60)), s * (1 + .12 * Cos(q * 52))));
                while (n < q * 42 && u < .95) { n++; puff.Add(new Bit { P = new V3(p.X + R(-.15, .15), p.Y + R(-.15, .15), p.Z + R(-.15, .15)), V = new V3(R(-1.5, 1.5), R(-4, -1), R(-1.5, 1.5)), G = 0, Drag = 3, S = R(.1, .24) * z, Life = R(.3, .55), Out = .3, Bounce = null, C = Water[0] }); }
            };
        }

        /* ---------- 7. Twister ---------- */
        Action<double, double> Twister()
        {
            const int N = 44; Draw[] L = { NewDraw("funnel", "wind", true, 20), NewDraw("funnel", "wind", false, 21) };
            var leaf = NewBag("leaf", "leaf", 110, tint: true); leaf.Own = true; var dust = Puffs();
            (string m, double s, double a, double h)[] list = { ("chair", 1.15, .0, .62), ("flipflop", .95, 2.1, .34), ("flipflop", .95, 4.4, .8), ("cap", 1.15, 3.3, .5), ("cup", 1.05, 5.2, .24), ("cup", 1.05, 1.1, .9) };
            var things = Array.ConvertAll(list, k => NewDraw(k.m, "painted"));
            Hop(1.2); var K = Cols("#6f9a3a", "#a8b84a", "#c98a34", "#557f30"); var lv = new (double a, double h, double r, double w, double s, Rgb k, double d)[95];
            for (int k = 0; k < 95; k++) lv[k] = (R(TAU), R(), R(.9, 1.45), R(7, 11), R(.08, .17), Pick(K), R(.5));
            int n = 0; double HH = 8.2 * z; double[][] A = { new double[(N + 1) * (N + 1) * 3], new double[(N + 1) * (N + 1) * 3] }; Rgb sand = Rgb.Hex("#dcc9a4");
            double Rad(double y) => MR * .75 + 1.75 * Math.Pow(y, 1.55) * z;
            (double x, double z) Bend(double y, double t) => (Sin(t * 4.2 + y * 3.4) * .5 * y * z, Cos(t * 3.6 + y * 2.8) * .35 * y * z);
            return (t, dt) =>
            {
                double up = Ease(0, .5, t), gone = Ease(1.75, 2.35, t), k = up * (1 - gone), lift = gone * 3.5 * z;
                for (int j = 0; j < 2; j++)
                {
                    var o = L[j]; o.Visible = k > .02;
                    for (int v = 0, q = 0; v <= N; v++) for (int i = 0; i <= N; i++, q += 3)
                    {
                        double y = 1 - v / (double)N, a = PI / 2 - i / (double)N * TAU; var b = Bend(y, t); double r = Rad(y) * (j != 0 ? .72 : 1) * (.25 + .75 * k) * (1 + .07 * Sin(a * 3 + y * 20 - t * 20));
                        A[j][q] = Cos(a) * r + b.x; A[j][q + 1] = y * HH * up; A[j][q + 2] = Sin(a) * r + b.z;
                    }
                    Tube(o, A[j], N, N, false); o.Put(new V3(c.X, TOP - .1 + lift, c.Z), Rot.None, 1);
                    o.MapX = t * (j != 0 ? 2.4 : 1.7); o.MapY = -t * (j != 0 ? .9 : .6); o.TileX = j != 0 ? 1 : 2; o.TileY = j != 0 ? 1.4 : 1.6; o.Opacity = (j != 0 ? .85 : 1) * (1 - gone);
                }
                leaf.D.Pieces.Clear();
                foreach (var l in lv)
                {
                    double q = t - l.d; if (q < 0) continue; R(); R(); R(); /* unused, keeps the numbers in step with the browser */ double h = (l.h + q * .42) % 1, a = l.a + q * l.w * (1.5 - h * .6), r = Rad(h) * l.r + gone * 2.6, s = l.s * z * Clamp(q * 5) * (1 - Ease(2.0, 2.45, t)); var b = Bend(h, t);
                    leaf.D.Pieces.Add(new Piece { P = new V3(c.X + b.x + Cos(a) * r, TOP + h * HH * up + lift * .4, c.Z + b.z + Sin(a) * r), Q = Rot.Euler(a * 2, a, q * 9), S = new V3(s, s, s), C = l.k });
                }
                leaf.D.Visible = leaf.D.Pieces.Count > 0;
                for (int j = 0; j < things.Length; j++)
                {
                    var u = list[j]; double q = Math.Max(0, t - .18), h = Clamp(u.h * Ease(0, .75, q) + .05 * Sin(t * 5 + u.a)), a = u.a + q * 7.2, r = Rad(h) + .62 * z + gone * 3.2; var b = Bend(h, t);
                    things[j].Visible = t > .18 && t < 2.5; things[j].Put(new V3(c.X + b.x + Cos(a) * r * Ease(0, .4, q), TOP + h * HH + lift * .3, c.Z + b.z + Sin(a) * r * Ease(0, .4, q)), Rot.Euler(q * 3 + u.a, a * 1.3, q * 2.2), u.s * z * Ease(0, .3, q) * (1 - Ease(2.05, 2.45, t)) + .001);
                }
                while (n < t * 30 && t < 1.7) { n++; double a = R(TAU); dust.Add(new Bit { P = new V3(c.X + Cos(a) * MR * .5, TOP, c.Z + Sin(a) * MR * .5), V = new V3(-Sin(a) * 2.5, R(3, 6), Cos(a) * 2.5), G = 0, Drag = 3, S = R(.1, .24) * z, In = .2, Life = R(.35, .6), Out = .35, Bounce = null, C = sand }); }
            };
        }

        /* ---------- 8. Lights Out ---------- */
        /// 0 to 1: how dark the yard is in Lights Out (Roman Candle only goes to dusk, and its cup dims with the yard, so this stays 0). The cup that was hit and the die in it are drawn on top of the dark (see NOTES.md).
        public double Dark { get; private set; }
        Action<double, double> LightsOut()
        {
            // a dark sheet over the picture, light on the table, beams, then glowing dots that face the camera
            var dark = NewDraw("sheet", "dark", false, 50); var pools = new Draw[3]; var beams = new Draw[4];
            for (int j = 0; j < 3; j++) pools[j] = NewDraw("flat", "pool", false, 52 + j);
            for (int j = 0; j < 4; j++) beams[j] = NewDraw("beam", "beam", false, 60);
            Draw spk = NewGlow(63), motes = NewGlow(61), bulbs = NewGlow(61), phones = NewGlow(61);
            var B = Bulbs();
            long own = 5; double r() { own = own * 16807 % 2147483647; return own / 2147483647.0; }
            var F = new List<V3>(); for (int k = 0; k < 46; k++) F.Add(new V3(-15 + r() * 30, 1.6 + r() * 4.2, -13.2 + r() * .8));
            var Mo = new List<V3>(); for (int k = 0; k < 90; k++) Mo.Add(new V3((r() - .5) * 3.4, r() * 7, (r() - .5) * 3));
            var star = NewBag("star", "bright", 900, shadow: false, tint: true, queue: 62); var gold = Cols("#ffd34a", "#fff3c4", "#ffb21a"); const double HIT = .5; int n = 0; bool boom = false;
            return (t, dt) =>
            {
                double k = Ease(0, .22, t) * (1 - Ease(2.15, 2.5, t)); Dark = k; dark.Visible = k > .001; dark.Glow = k; dark.Put(default, Rot.None, 1);
                double on = Ease(.2, HIT, t) * (1 - Ease(2.1, 2.45, t)), pulse = 1 + .12 * Sin(t * 9);
                for (int j = 0; j < 3; j++) { pools[j].Visible = on > .01; double s = (j < 2 ? 3.4 : 2.2) * z * pulse * 1.4; pools[j].One = new Piece { P = new V3(c.X, T + .02 + j * .004, c.Z), Q = Rot.None, S = new V3(s, s, s), C = new Rgb(on, on * .8, on * .46) }; }
                double[] angles = { -2.5, -.65, .65 + PI * .6, 2.5 + PI * .06 };
                for (int j = 0; j < 4; j++)
                {
                    double a = angles[j], sw = 1 - Ease(.12, HIT, t); V3 from = new V3(c.X + Cos(a) * 7, 15, c.Z + Sin(a) * 5 - 2), to = new V3(c.X + Sin(t * 9 + j * 1.7) * 5 * sw, TOP - .35, c.Z + Cos(t * 8 + j * 2.1) * 4 * sw), d = from - to;
                    beams[j].Visible = k > .02; beams[j].Glow = k * .75; beams[j].Time = t + j * 3; beams[j].Put(from, Rot.FromUp(d.Unit), new V3(z * 1.1, d.Length, z * 1.1));
                }
                Dots(bulbs, B, default, 2.6, k, j => t < HIT ? 0 : .35 + .65 * (.5 + .5 * Sin(t * 15 - j * 1.25))); Dots(phones, F, default, .85, k, j => Ease(.35 + j % 7 * .07, .6 + j % 7 * .07, t) * (.55 + .45 * Sin(t * 5 + j * 2.4)));
                Dots(motes, Mo, new V3(c.X - Sin(t * .6) * .3, TOP - .5 + t * .25, c.Z), .11, k, j => on * (.35 + .35 * Sin(t * 4 + j * 1.9)));
                GlowOn(spk, star, z, z < 1 ? .5 : .75, new Rgb(1, .72, .3));
                if (t >= HIT && !boom) { boom = true; Hop(1.2); for (int j = 0; j < 64; j++) { double a = j / 64.0 * TAU; star.Add(new Bit { P = new V3(c.X, TOP, c.Z), V = Out(a, (j % 2 != 0 ? 9 : 6) * z, (j % 2 != 0 ? 6 : 12) * z), Drag = 1.6, G = .45, S = .055 * z, Thin = .5, Long = 1.5, Along = .42, C = Pick(gold), Life = R(.7, 1), Out = .5, Bounce = .4, Size = .05 }); } }
                while (n < (t - HIT) * 330 && t < 1.75) { n++; double a = R(TAU); star.Add(new Bit { P = new V3(c.X, TOP, c.Z), V = Out(a, R(0, 3.4) * z, R(13, 20.5) * z), G = .72, S = R(.028, .06) * z, Thin = .55, Long = 1.5, Along = .3, C = Pick(gold), Life = R(.7, 1.15), Out = .35, Size = .05, Bounce = .35 }); }
            };
        }

        /* ---------- 9. Shark Attack, the Pool Party prize ---------- */
        /// The shark at rest, from the mesh "shark" in meshes.bytes: corners, light directions, and 1 for every corner of the lower jaw. CupBoom.Load fills these in.
        public static float[] SharkCorners, SharkNormals, SharkJaw;
        Action<double, double> Shark()
        {
            float[] ZP = SharkCorners, ZN = SharkNormals, ZF = SharkJaw; int count = ZF.Length; const double HINGEX = .5, HINGEY = -.1, NOSE = 1.86, TAIL = 2.35;
            var beach = Cols("#e8322a", "#fff8ea", "#1f6fd6", "#fff8ea", "#ffc51f", "#fff8ea");
            Draw o = NewDraw("shark", "shark"), toy = NewDraw("beach", "beach"); o.Verts = new float[count * 3]; o.Normals = new float[count * 3];
            Bag gore = NewBag("gore", "gore", 40, tint: true), wet = NewBag("wet", "wet", 70, shadow: false, queue: 10), drop = Drops(); var column = Spout(out double thick);
            double dir = c.X > 0 ? -1 : 1, big = .95 * z, HIGH = 4.7 * z, SIDE = 1.4 * z; const double GO = .5, BITE = .98, IN = 1.72, GONE = 2.06;
            Action<Bit, bool> splat = (b, on) => Splat(wet, b, on);
            void Splash(int n0, double lo, double hi, double w)
            {
                for (int k = 0; k < n0; k++) { double a = R(TAU), e = Math.Sqrt(R()); drop.Add(new Bit { P = new V3(c.X + Cos(a) * e * MR * .8, TOP, c.Z + Sin(a) * e * MR * .8), V = Out(a, (.25 + e) * w * z, R(lo, hi) * z), S = R(.035, .095) * z, Size = .05, Along = .075, C = Water[R() < .45 ? 0 : R() < .5 ? 1 : 2], Life = R(.8, 1.3), Out = .4, Hit = splat }); }
            }
            // The way it swims: up out of the cup, over the top and back down into the cup. Measured once, so it moves at a speed we choose.
            double yaw = .32 * dir, cy = Cos(yaw), sy = Sin(yaw); const int M = 160; var line = new (double x, double y, double d)[M + 1];
            (double x, double y) Way(double q) { double h = HIGH * Sin(PI * q); return ((SIDE * Sin(TAU * q) + .85 * z * Sin(PI * q)) * Ease(0, 1.9 * (z * .7), h), h); }
            for (int k = 1; k <= M; k++) { var a = Way((k - 1) / (double)M); var b = Way(k / (double)M); line[k] = (b.x, b.y, line[k - 1].d + Math.Sqrt((b.x - a.x) * (b.x - a.x) + (b.y - a.y) * (b.y - a.y))); }
            double L = line[M].d;
            (double x, double y) Heading(int j) { var p = line[Math.Max(0, j - 1)]; var n = line[Math.Min(M, j + 1)]; double x = n.x - p.x, y = n.y - p.y, l = Math.Sqrt(x * x + y * y); return (x / l, y / l); }
            (double x, double y, double tx, double ty) On(double d)
            {
                if (d <= 0) return (0, d, 0, 1); if (d >= L) return (0, L - d, 0, -1);
                int a = 0, b = M; while (b - a > 1) { int m = (a + b) >> 1; if (line[m].d <= d) a = m; else b = m; }
                var A = line[a]; var B = line[b]; double k = (d - A.d) / (B.d - A.d); var u = Heading(a); var v = Heading(b); double x = Mix(u.x, v.x, k), y = Mix(u.y, v.y, k), l = Math.Sqrt(x * x + y * y);
                return (Mix(A.x, B.x, k), Mix(A.y, B.y, k), x / l, y / l);
            }
            // where its nose is, in feet along the way: out fast, slow over the top, down fast
            double LEN = (NOSE + TAIL) * big; (double t, double p, double v)[] key = { (GO, -.2, 14), (BITE, L * .44, 8.2), (1.32, L * .6, 7.5), (IN, L, 15), (GONE, L + LEN + .3, 13) };
            double Nose(double t) { int k = 0; while (k < key.Length - 2 && t > key[k + 1].t) k++; var A = key[k]; var B = key[k + 1]; double h = B.t - A.t, u = Clamp((t - A.t) / h), v = 1 - u; return (1 + 2 * u) * v * v * A.p + u * v * v * h * A.v * z + u * u * (3 - 2 * u) * B.p - u * u * v * h * B.v * z; }
            var bite = On(L * .44 - .12 * z);
            var foam = new (Bit b, double s, double a, double e, double w)[60];
            for (int k = 0; k < 60; k++) { double s = R(.08, .17) * z; var b = new Bit { P = new V3(c.X, TOP, c.Z), Held = true, S = s, C = Water[k % 5 < 3 ? 0 : 1], Life = 2.55, In = .1, Out = .1 }; drop.Add(b); foam[k] = (b, s, k * 2.4, Math.Sqrt((k + .5) / 60), R(TAU)); }
            Hop(.9, .5); Splash(70, 8, 15, 4); bool popped = false, burst = false, back = false; int n = 0;
            return (t, dt) =>
            {
                // the ball: up on a squirt of water, then it hangs there a moment too long
                toy.Visible = t < BITE;
                if (toy.Visible)
                {
                    double q = Clamp(t / (BITE - .06)), e = 1 - Math.Pow(1 - q, 2.4), r = .8 * z * (.12 + .88 * Ease(0, .24, t)), x = dir * bite.x * e * Ease(.05, .8, q), y = TOP + bite.y * e + .12 * Sin(t * 9) * q;
                    toy.Put(new V3(c.X + x * cy, y, c.Z - x * sy + .05), Rot.Euler(t * 3.1, t * 2.2, .5 + t * 2), Math.Min(r, MR * .9 + Math.Max(0, y - TOP) * .8));
                }
                double up1 = Ease(0, .14, t) * (1 - Ease(.2, .5, t)), up2 = Ease(GO - .03, GO + .13, t) * (1 - Ease(GO + .3, GO + .72, t)), up3 = Ease(GONE - .12, GONE + .03, t) * (1 - Ease(GONE + .12, GONE + .46, t)), H = Math.Max(Math.Max(1.5 * up1, 2.7 * up2), 3.5 * up3) * z; column(t, H, .22, 0);
                foreach (var f in foam)
                {
                    double w = Mix(MR * .6, .62 * thick, Open(H)) * f.e; f.b.S = f.s * Ease(.1, .7, H) + 1e-4; // no water, no foam
                    f.b.P = new V3(c.X + Cos(f.a + t) * w + Sin(4 + t * 5) * .07, TOP + H - (.42 * f.e * f.e * f.e * z - .1 * Sin(t * 9 + f.w) * z) * Ease(0, .8, H), c.Z + Sin(f.a + t) * w);
                }
                if (t >= GO && !burst) { burst = true; Hop(1.2, .35); Splash(170, 9, 20, 4.6); }
                if (t >= GONE - .1 && !back) { back = true; Hop(1.2, .4); Splash(210, 9, 21, 5); }
                while (n < Math.Min(t - GO, 1.2) * 70)
                {
                    n++; if (!o.Visible) { for (int k = 0; k < 6; k++) R(); continue; }
                    int j = (int)Math.Floor(R() * count) * 3; if (o.Verts[j + 1] <= .4) continue;
                    drop.Add(new Bit { P = new V3(c.X + o.Verts[j], TOP + o.Verts[j + 1], c.Z + o.Verts[j + 2]), V = new V3(R(-1.5, 1.5), R(-2, 2), R(-1.5, 1.5)), S = R(.03, .07) * z, Size = .04, Along = .07, C = Pick(Water), Life = 1.2, Hit = splat });
                }
                if (t >= BITE && !popped)
                {
                    popped = true; var p = new V3(c.X + dir * bite.x * cy, TOP + bite.y, c.Z - dir * bite.x * sy);
                    for (int k = 0; k < 6; k++) { double a = k / 6.0 * TAU + .4; gore.Add(new Bit { P = new V3(p.X + Cos(a) * .3 * z, p.Y + Sin(a) * .3 * z, p.Z + .1), V = new V3(Cos(a) * R(6, 9) * z, Sin(a) * R(5, 8) * z + 3, R(-2, 5) * z), Drag = 1.1, G = .75, S = .74 * z, Spin = new V3(R(-10, 10), R(-10, 10), R(-10, 10)), C = beach[k], Life = R(.9, 1.15), In = .001, Out = .35, Size = .1, Bounce = .3 }); }
                    for (int k = 0; k < 34; k++) { double a = R(TAU), e = R(4, 12) * z; gore.Add(new Bit { P = p, V = new V3(Cos(a) * e, Sin(a) * e + 2, R(-5, 5) * z), Drag = 2, G = .6, S = R(.08, .19) * z, Spin = new V3(R(-14, 14), R(-14, 14), R(-14, 14)), C = beach[k % 6], Life = R(.6, 1.1), In = .001, Out = .3, Size = .05, Bounce = .3 }); }
                }
                // the shark: every corner is carried along the way, and squeezed to fit wherever it passes through the opening
                double dd = Nose(t); o.Visible = t >= GO && dd < L + LEN; if (!o.Visible) return;
                double wide = Ease(GO + .02, GO + .2, t), shut = Ease(BITE - .045, BITE, t), chew = t > BITE ? .3 * Math.Exp(-(t - BITE) * 5) * Math.Abs(Sin((t - BITE) * 24)) : 0, grin = .16 * Ease(BITE + .2, BITE + .4, t);
                double gape = Mix(.12 + .62 * wide, 0, shut) + chew + grin * (1 - Ease(IN - .12, IN, t)), ca = Cos(-gape), sa = Sin(-gape), lift = gape * .32, cl = Cos(lift), sl = Sin(lift), wag = t * 17;
                for (int k = 0, j = 0; k < count; k++, j += 3)
                {
                    double x = ZP[j], y = ZP[j + 1], w = ZP[j + 2], nx = ZN[j], ny = ZN[j + 1], nz = ZN[j + 2];
                    if (ZF[k] > .5f) { double a0 = x - HINGEX, b0 = y - HINGEY, q = nx; x = HINGEX + a0 * ca - b0 * sa; y = HINGEY + a0 * sa + b0 * ca; nx = q * ca - ny * sa; ny = q * sa + ny * ca; }
                    else if (x > HINGEX) { double f = Ease(.4, .9, x), cf = Mix(1, cl, f), sf = Mix(0, sl, f), a0 = x - HINGEX, b0 = y - HINGEY, q = nx; x = HINGEX + a0 * cf - b0 * sf; y = HINGEY + a0 * sf + b0 * cf; nx = q * cf - ny * sf; ny = q * sf + ny * cf; }
                    double bend = Clamp((.2 - x) / 2.2); w += .42 * bend * bend * Sin(wag + x * 1.6); // the tail beats side to side
                    var P = On(dd - (NOSE - x) * big); double h = P.y, room = h <= 0 ? MR * .8 / (.95 * big) : Mix(MR * .85 / (.95 * big), 1, Ease(0, 1.5 * z, h)), K = Math.Min(1, room) * (h < -.45 ? 0 : 1);
                    double a = y * big * K, X = P.x + P.ty * a, Y = P.y - P.tx * a, mx = nx * P.tx + ny * P.ty, my = nx * P.ty - ny * P.tx, W = w * big * K;
                    o.Verts[j] = (float)(dir * X * cy + W * sy); o.Verts[j + 1] = (float)Math.Max(Y, -.45); o.Verts[j + 2] = (float)(-dir * X * sy + W * cy);
                    o.Normals[j] = (float)(dir * mx * cy + nz * sy); o.Normals[j + 1] = (float)my; o.Normals[j + 2] = (float)(-dir * mx * sy + nz * cy);
                }
                o.Put(new V3(c.X, TOP, c.Z), Rot.None, 1);
            };
        }
    }
}
