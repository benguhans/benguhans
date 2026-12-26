import CoreText
import Foundation
// kullanım: glyph FONT SIZE TEXT  -> genişlik \n path
let a=CommandLine.arguments
let font=CTFontCreateWithName(a[1] as CFString,CGFloat(Double(a[2])!),nil)
guard (CTFontCopyPostScriptName(font) as String)==a[1] else { FileHandle.standardError.write("font yok: \(a[1]) -> \(CTFontCopyPostScriptName(font))\n".data(using:.utf8)!); exit(1) }
let s=NSAttributedString(string:a[3],attributes:[NSAttributedString.Key(kCTFontAttributeName as String):font])
let line=CTLineCreateWithAttributedString(s); let w=CTLineGetTypographicBounds(line,nil,nil,nil)
var d=""; func n(_ v:CGFloat)->String{ let r=(v*10).rounded()/10; return r==r.rounded() ? String(Int(r)) : String(format:"%.1f",r) }
for run in CTLineGetGlyphRuns(line) as! [CTRun]{ let c=CTRunGetGlyphCount(run); var g=[CGGlyph](repeating:0,count:c),p=[CGPoint](repeating:.zero,count:c)
 CTRunGetGlyphs(run,CFRangeMake(0,0),&g); CTRunGetPositions(run,CFRangeMake(0,0),&p)
 let f=(CTRunGetAttributes(run) as NSDictionary)[kCTFontAttributeName as String] as! CTFont
 for i in 0..<c { guard let path=CTFontCreatePathForGlyph(f,g[i],nil) else {continue}; let o=p[i]
  func q(_ k:CGPoint)->String{ n(k.x+o.x)+" "+n(-(k.y+o.y)) }
  path.applyWithBlock{ e in let t=e.pointee.points; switch e.pointee.type{ case .moveToPoint:d+="M"+q(t[0]); case .addLineToPoint:d+="L"+q(t[0]); case .addQuadCurveToPoint:d+="Q"+q(t[0])+" "+q(t[1]); case .addCurveToPoint:d+="C"+q(t[0])+" "+q(t[1])+" "+q(t[2]); case .closeSubpath:d+="Z"; @unknown default:break } } } }
print(w); print(d)
