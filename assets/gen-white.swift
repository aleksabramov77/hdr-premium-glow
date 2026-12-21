import CoreImage
import Foundation
let out = CommandLine.arguments[1]
let size = CGRect(x: 0, y: 0, width: 600, height: 600)
let ctx = CIContext()
let sdr = CIImage(color: CIColor(red: 1, green: 1, blue: 1)).cropped(to: size)
let lin = CGColorSpace(name: CGColorSpace.extendedLinearSRGB)!
let hdrColor = CIColor(red: 8, green: 8, blue: 8, alpha: 1, colorSpace: lin)!
let hdr = CIImage(color: hdrColor).cropped(to: size)
let srgb = CGColorSpace(name: CGColorSpace.sRGB)!
let opts: [CIImageRepresentationOption: Any] = [.hdrImage: hdr]
let jpg = ctx.jpegRepresentation(of: sdr, colorSpace: srgb, options: opts)!
try! jpg.write(to: URL(fileURLWithPath: out + "/white-gainmap.jpg"))
try! ctx.writeHEIFRepresentation(of: sdr, to: URL(fileURLWithPath: out + "/white-gainmap.heic"), format: .RGBA8, colorSpace: srgb, options: opts)
let p3pq = CGColorSpace(name: CGColorSpace.itur_2100_PQ)!
let pq = ctx.jpegRepresentation(of: hdr, colorSpace: p3pq, options: [:])!
try! pq.write(to: URL(fileURLWithPath: out + "/white-pq.jpg"))
print("ok")
